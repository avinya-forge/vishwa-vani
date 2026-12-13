'use client'

import React, { useEffect, useState } from 'react'

export function AnimatedStat({ targetCount }: { targetCount: number }) {
  // Start at the real value so server HTML and no-JS readers see the number (UX-307).
  const [count, setCount] = useState(targetCount)

  useEffect(() => {
    if (typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) {
      setCount(targetCount)
      return
    }
    let start = 0
    if (start === targetCount) return
    setCount(0)

    const totalDuration = 2000
    const incrementTime = (totalDuration / targetCount) * 5

    const timer = setInterval(() => {
      start += Math.ceil(targetCount / 100)
      if (start > targetCount) {
        setCount(targetCount)
        clearInterval(timer)
      } else {
        setCount(start)
      }
    }, incrementTime)

    return () => clearInterval(timer)
  }, [targetCount])

  return <span>{count.toLocaleString()}</span>
}
