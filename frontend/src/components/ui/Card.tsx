import { HTMLAttributes, forwardRef } from 'react'
import { cn } from '../../lib/utils'
import { motion } from 'framer-motion'

interface CardProps extends HTMLAttributes<HTMLDivElement> {
  hover?: boolean
  glass?: boolean
}

export const Card = forwardRef<HTMLDivElement, CardProps>(
  ({ className, hover = false, glass = false, children, ...props }, ref) => {
    const Component = hover ? motion.div : 'div'
    
    const baseStyles = 'rounded-xl p-6 transition-all duration-300'
    const glassStyles = glass ? 'glass' : 'bg-gray-800/50 border border-gray-700/50'
    const hoverStyles = hover ? 'card-hover cursor-pointer' : ''

    const motionProps = hover ? {
      whileHover: { y: -5 },
      transition: { duration: 0.2 }
    } : {}

    return (
      <Component
        ref={ref}
        className={cn(baseStyles, glassStyles, hoverStyles, className)}
        {...(hover ? motionProps : {})}
        {...props}
      >
        {children}
      </Component>
    )
  }
)

Card.displayName = 'Card'

