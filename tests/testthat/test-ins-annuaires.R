test_that("ins_demographics_annual covers 1995-2021 with valid vital statistics", {
  data("ins_demographics_annual", package = "tncensus")
  d <- ins_demographics_annual
  expect_equal(nrow(d), 27L)
  expect_equal(ncol(d), 21L)
  expect_equal(d$year, 1995L:2021L)

  expect_false(anyNA(d$population_thousands))
  expect_false(anyNA(d$births))
  expect_false(anyNA(d$infant_mortality_rate))
  expect_equal(d$infant_mortality_rate[d$year == 2002L], 22.1)
  expect_true(all(d$population_thousands > 8500 & d$population_thousands < 12500))
  expect_true(all(diff(d$population_thousands) > 0))
  expect_true(all(d$tfr > 1.5 & d$tfr < 3.0))
  expect_true(all(d$life_expectancy_total > 70 & d$life_expectancy_total < 80))
})

test_that("ins_demographics_annual is internally consistent", {
  data("ins_demographics_annual", package = "tncensus")
  d <- ins_demographics_annual
  # male + female = total (thousands, rounding tolerance)
  expect_true(all(abs(d$pop_male_thousands + d$pop_female_thousands - d$population_thousands) <= 0.2))
  # crude birth rate = births / population
  expect_true(all(abs(d$births / d$population_thousands - d$crude_birth_rate) <= 0.15))
  # natural increase (%) = (CBR - CDR) / 10
  expect_true(all(abs((d$crude_birth_rate - d$crude_death_rate) / 10 - d$natural_increase_pct) <= 0.02))
  # stillbirth rate = stillbirths / births * 1000
  expect_true(all(abs(d$stillbirths / d$births * 1000 - d$stillbirth_rate) <= 0.15))
  # nuptiality rate = 2 * marriages / population (1995-2020; 2021 revised denominator)
  d_pre21 <- d[d$year <= 2020L, ]
  expect_true(all(abs(2 * d_pre21$marriages / d_pre21$population_thousands - d_pre21$nuptiality_rate) <= 0.15))
  # regression guard: fused Arabic/digit tokens once truncated these to 3 digits
  expect_equal(d$marriages[d$year == 2000], 63902)
  expect_equal(d$stillbirths[d$year == 2000], 1641)
  expect_equal(d$life_expectancy_total[d$year == 1999], 72.5)
})

test_that("ins_demographics_editions keeps every vintage", {
  data("ins_demographics_editions", package = "tncensus")
  e <- ins_demographics_editions
  expect_equal(length(unique(e$edition)), 18L)
  expect_equal(sum(e$metric == "births"), 92L)
  expect_equal(sum(e$metric == "population_thousands"), 92L)
  expect_equal(sum(e$metric == "marriages"), 92L)
  expect_equal(sum(e$metric == "infant_mortality_rate"), 92L)
  expect_false(anyDuplicated(e[, c("metric", "year", "edition")]) > 0)
  # documented revision: 2017 TFR revised from 2.21 to 2.29
  tfr17 <- e$value[e$metric == "tfr" & e$year == 2017]
  expect_true(all(c(2.21, 2.29) %in% tfr17))
})
