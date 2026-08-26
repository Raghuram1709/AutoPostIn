import type { Variants } from "motion/react";

export const menuVariants: Variants = {
  hidden: {
    opacity: 0,
    y: 12,
    scale: 0.96,
    rotate: -6,
  },

  visible: {
    opacity: 1,
    y: 0,
    scale: 1,
    rotate: 0,
    transition: {
      duration: 0.2,
      ease: "easeOut",
      when: "beforeChildren",
      staggerChildren: 0.06,
    },
  },

  exit: {
    opacity: 0,
    y: 12,
      scale: 0.96,
    rotate:-6,
    transition: {
      duration: 0.15,
    },
  },
};

export const itemVariants: Variants = {
  hidden: {
    opacity: 0,
    x: -10,
  },

  visible: {
    opacity: 1,
    x: 0,
  },
};
