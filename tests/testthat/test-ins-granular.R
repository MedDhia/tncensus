test_that("ins_poverty_delegations covers all 264 delegations with valid rates", {
  data("ins_poverty_delegations", package = "tncensus")
  d <- ins_poverty_delegations
  expect_equal(nrow(d), 264L)
  expect_equal(ncol(d), 12L)
  expect_false(anyDuplicated(d$delegation_code) > 0)
  expect_false(anyNA(d$governorate_code))
  expect_equal(sum(d$population_2014), 10982476L)
  wt_pov <- sum(d$population_2014 * d$poverty_rate) / sum(d$population_2014)
  expect_true(abs(wt_pov - 15.15) < 0.05)
  expect_true(all(d$poverty_ci95_low <= d$poverty_rate & d$poverty_rate <= d$poverty_ci95_high))
})

test_that("ins_population_estimates covers 279 delegations and 350 communes for 2025-2026", {
  data("ins_population_estimates", package = "tncensus")
  d <- ins_population_estimates
  expect_equal(nrow(d), 1258L)
  expect_false(anyNA(d$governorate_code))
  expect_equal(sort(unique(d$year)), c(2025L, 2026L))

  for (yr in c(2025L, 2026L)) {
    sub <- d[d$year == yr, ]
    expect_equal(sum(sub$level == "delegation"), 279L)
    expect_equal(sum(sub$level == "commune"), 350L)
    del_tot <- sum(sub$population[sub$level == "delegation"])
    com_tot <- sum(sub$population[sub$level == "commune"])
    expect_true(abs(del_tot - com_tot) <= 10L)
  }
})

test_that("ins_regional_gdp regional shares sum to 100% per sector and year", {
  data("ins_regional_gdp", package = "tncensus")
  d <- ins_regional_gdp
  expect_equal(nrow(d), 420L)
  expect_equal(sort(unique(d$year)), c(2013L, 2016L))
  expect_equal(length(unique(d$region_name_fr)), 7L)
  expect_equal(length(unique(d$sector)), 30L)
  sums <- aggregate(region_share_of_sector_pct ~ year + sector, data = d, FUN = sum)
  expect_true(all(abs(sums$region_share_of_sector_pct - 100) < 0.01))
})

test_that("ins_rne_governorates and ins_rne_delegations match exactly across 2005-2024", {
  data("ins_rne_governorates", package = "tncensus")
  data("ins_rne_delegations", package = "tncensus")
  g <- ins_rne_governorates
  d <- ins_rne_delegations

  expect_equal(nrow(g), 480L)
  expect_equal(length(unique(g$governorate_code)), 24L)
  expect_equal(range(g$year), c(2005L, 2024L))
  expect_equal(g$net_entries, g$enterprises_entries - g$enterprises_exits)

  expect_equal(nrow(d), 5260L)
  expect_equal(length(unique(d$governorate_code)), 24L)
  expect_equal(range(d$year), c(2005L, 2024L))

  # Delegation sums equal governorate sums to the exact firm across all 20 years
  rg <- aggregate(enterprises_active ~ year, data = g, FUN = sum)
  rd <- aggregate(enterprises_active ~ year, data = d, FUN = sum)
  m <- merge(rg, rd, by = "year", suffixes = c("_gov", "_del"))
  expect_equal(m$enterprises_active_gov, m$enterprises_active_del)
  expect_equal(m$enterprises_active_gov[m$year == 2024L], 836808L)
})
