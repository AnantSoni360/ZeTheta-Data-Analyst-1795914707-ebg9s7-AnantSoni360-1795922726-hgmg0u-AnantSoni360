# Sensitivity Visualization in R (ggplot2 script)
# Pinnacle Fixed Income Partners | Project 1B: Convexity Sensitivity AI Agent
# Author: Anant (ID: 483553B)

# Check if ggplot2 is available
if (requireNamespace("ggplot2", quietly = TRUE)) {
  library(ggplot2)
  
  df <- read.csv("sensitivity_results.csv")
  
  p <- ggplot(df, aes(x = YieldShift_bps)) +
    geom_line(aes(y = DurationEffect_Pct, color = "Duration Only (Linear)"), linetype = "dashed", size = 1) +
    geom_line(aes(y = TotalPredictedChange_Pct, color = "Duration + Convexity (Taylor)"), size = 1.2) +
    geom_hline(yintercept = 0, linetype = "dotted", color = "grey50") +
    geom_vline(xintercept = 0, linetype = "dotted", color = "grey50") +
    scale_color_manual(values = c("Duration Only (Linear)" = "#1B365D", "Duration + Convexity (Taylor)" = "#D4AF37")) +
    labs(
      title = "Pinnacle Fixed Income Partners: Portfolio Convexity Effect",
      subtitle = "Asymmetric Price Protection Under Non-Linear Yield Shocks (-300 bps to +300 bps)",
      x = "Parallel Yield Curve Shift (bps)",
      y = "Portfolio Percentage Value Change (%)",
      color = "Model Formulation"
    ) +
    theme_minimal() +
    theme(legend.position = "bottom")
    
  ggsave("convexity_sensitivity_curve.png", p, width = 9, height = 5, dpi = 300)
  cat("Successfully saved convexity_sensitivity_curve.png\n")
} else {
  cat("ggplot2 package not installed, script ready for external execution.\n")
}
