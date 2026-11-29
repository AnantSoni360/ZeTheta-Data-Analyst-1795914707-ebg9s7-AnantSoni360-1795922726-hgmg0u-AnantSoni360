# Duration and Convexity Sensitivity Analysis in R
# Pinnacle Fixed Income Partners | Project 1B: Convexity Sensitivity AI Agent
# Author: Anant (ID: 483553B)

# Load libraries
suppressPackageStartupMessages({
  library(stats)
})

# Analytical Taylor approximation function
taylor_price_change <- function(mod_dur, conv, dy_bps) {
  dy <- dy_bps / 10000
  delta_p_pct <- (-mod_dur * dy) + (0.5 * conv * (dy^2))
  return(delta_p_pct * 100)
}

# Empirical sensitivity matrix across yield shift grid (-300 to +300 bps)
yield_shifts <- seq(-300, 300, by = 25)
port_mod_dur <- 4.2031
port_conv <- 44.0612

dur_only_effects <- sapply(yield_shifts, function(dy) {
  dy_dec <- dy / 10000
  return(-port_mod_dur * dy_dec * 100)
})

conv_effects <- sapply(yield_shifts, function(dy) {
  dy_dec <- dy / 10000
  return(0.5 * port_conv * (dy_dec^2) * 100)
})

total_taylor_effects <- dur_only_effects + conv_effects

sensitivity_df <- data.frame(
  YieldShift_bps = yield_shifts,
  DurationEffect_Pct = dur_only_effects,
  ConvexityEffect_Pct = conv_effects,
  TotalPredictedChange_Pct = total_taylor_effects
)

# Export results
write.csv(sensitivity_df, "sensitivity_results.csv", row.names = FALSE)
cat("Successfully generated sensitivity_results.csv with", nrow(sensitivity_df), "scenario rows.\n")
