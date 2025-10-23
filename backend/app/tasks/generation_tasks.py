"""Celery tasks for answer generation (Mode 2)"""
from app.worker import celery_app
from app.services.document_processor import DocumentProcessor
from app.services.rag_service import RAGService
from app.services.format_replicator import FormatReplicator
from app.core.config import settings
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.units import inch
import os
import re
import logging
import uuid

logger = logging.getLogger(__name__)


@celery_app.task(bind=True)
def generate_answers_task(self, assignment_file_id: str, use_handwriting: bool = False, tone: str = "academic"):
    """
    Background task to generate answers for an assignment:
    1. Parse questions from the assignment PDF
    2. For each question, use RAG to generate an answer
    3. (Optional) Apply handwriting style
    4. Generate a PDF with questions and answers
    """
    try:
        logger.info(f"Generating answers for assignment: {assignment_file_id}")
        
        # Update task state
        self.update_state(
            state='PROGRESS',
            meta={'progress': 5, 'message': 'Loading assignment...'}
        )
        
        # Initialize services
        processor = DocumentProcessor()
        rag_service = RAGService()
        format_replicator = FormatReplicator()
        
        # Load assignment file
        file_path = os.path.join(settings.UPLOAD_DIR, f"{assignment_file_id}.pdf")
        
        # Extract text from assignment
        self.update_state(
            state='PROGRESS',
            meta={'progress': 10, 'message': 'Extracting questions...'}
        )
        
        text = processor.extract_text_from_pdf(file_path)
        
        # Parse questions (simple regex-based approach)
        questions = self._parse_questions(text)
        logger.info(f"Found {len(questions)} questions")
        
        if not questions:
            # If no questions found, treat entire text as one question
            questions = [{"number": 1, "text": "Provide a comprehensive summary of the assignment."}]
        
        # Generate answers for each question
        qa_pairs = []
        total_questions = len(questions)
        
        for idx, question in enumerate(questions):
            self.update_state(
                state='PROGRESS',
                meta={
                    'progress': 10 + (70 * (idx + 1) / total_questions),
                    'message': f'Generating answer for question {idx + 1}/{total_questions}...'
                }
            )
            
            # Generate answer using RAG
            answer = rag_service.get_response(question['text'])
            
            qa_pairs.append({
                'question_number': question['number'],
                'question': question['text'],
                'answer': answer
            })
        
        # Generate PDF
        self.update_state(
            state='PROGRESS',
            meta={'progress': 85, 'message': 'Generating PDF...'}
        )
        
        output_filename = f"{assignment_file_id}_answers_{uuid.uuid4().hex[:8]}.pdf"
        output_path = os.path.join(settings.GENERATED_DIR, output_filename)
        
        # Ensure directory exists
        os.makedirs(settings.GENERATED_DIR, exist_ok=True)
        
        self._generate_pdf(qa_pairs, output_path, tone)
        
        # Update task state
        self.update_state(
            state='PROGRESS',
            meta={'progress': 100, 'message': 'Answers generated successfully'}
        )
        
        return {
            'assignment_file_id': assignment_file_id,
            'output_filename': output_filename,
            'output_path': output_path,
            'num_questions': len(questions),
            'status': 'completed'
        }
    
    except Exception as e:
        logger.error(f"Error generating answers: {str(e)}")
        raise
    
    def _parse_questions(self, text: str) -> list:
        """
        Parse questions from assignment text.
        Looks for patterns like:
        - Q1. Question text
        - 1. Question text
        - Question 1: Question text
        """
        questions = []
        
        # Pattern 1: Q1., Q2., etc.
        pattern1 = re.finditer(r'Q(\d+)[.:)\s]+(.+?)(?=Q\d+[.:)\s]|$)', text, re.DOTALL | re.IGNORECASE)
        for match in pattern1:
            questions.append({
                'number': int(match.group(1)),
                'text': match.group(2).strip()
            })
        
        if questions:
            return questions
        
        # Pattern 2: 1., 2., etc. at start of line
        pattern2 = re.finditer(r'^(\d+)[.:)\s]+(.+?)(?=^\d+[.:)\s]|$)', text, re.MULTILINE | re.DOTALL)
        for match in pattern2:
            questions.append({
                'number': int(match.group(1)),
                'text': match.group(2).strip()
            })
        
        if questions:
            return questions
        
        # Pattern 3: Question 1:, Question 2:, etc.
        pattern3 = re.finditer(r'Question\s+(\d+)[.:)\s]+(.+?)(?=Question\s+\d+|$)', text, re.DOTALL | re.IGNORECASE)
        for match in pattern3:
            questions.append({
                'number': int(match.group(1)),
                'text': match.group(2).strip()
            })
        
        return questions
    
    def _generate_pdf(self, qa_pairs: list, output_path: str, tone: str = "academic"):
        """Generate a PDF with questions and answers"""
        doc = SimpleDocTemplate(output_path, pagesize=letter)
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=18,
            textColor='#1a1a1a',
            spaceAfter=30,
            alignment=1  # Center
        )
        
        question_style = ParagraphStyle(
            'Question',
            parent=styles['Heading2'],
            fontSize=12,
            textColor='#2c3e50',
            spaceAfter=10,
            spaceBefore=15
        )
        
        answer_style = ParagraphStyle(
            'Answer',
            parent=styles['BodyText'],
            fontSize=11,
            textColor='#34495e',
            spaceAfter=20,
            leading=16
        )
        
        # Build PDF content
        content = []
        
        # Title
        content.append(Paragraph("Assignment Answers", title_style))
        content.append(Spacer(1, 0.3 * inch))
        
        # Add each Q&A pair
        for qa in qa_pairs:
            # Question
            question_text = f"<b>Question {qa['question_number']}:</b> {qa['question']}"
            content.append(Paragraph(question_text, question_style))
            
            # Answer
            answer_text = f"<b>Answer:</b> {qa['answer']}"
            content.append(Paragraph(answer_text, answer_style))
            
            content.append(Spacer(1, 0.2 * inch))
        
        # Build PDF
        doc.build(content)
        logger.info(f"PDF generated: {output_path}")

