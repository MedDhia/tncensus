test_that("sgt1914 1911 census and 1901-1914 expulsions tables load with exact printed totals", {
  skip_if_not_installed("arrow")

  eur <- load_colonial_census("cens1911_europeans_circonscription")
  expect_equal(nrow(eur), 285L)
  expect_equal(sum(eur$value[eur$year == 1906L]), 128895)
  expect_equal(sum(eur$value[eur$year == 1911L]), 148476)
  expect_equal(sum(eur$value[eur$year == 1891L & eur$nationality == "french"]), 9973)
  expect_equal(sum(eur$value[eur$year == 1901L & eur$nationality == "french"]), 24201)
  expect_equal(sum(eur$value[eur$year == 1911L & eur$nationality == "french"]), 46044)

  mus <- load_colonial_census("cens1911_muslims_caidat")
  expect_equal(nrow(mus), 42L)
  expect_equal(sum(mus$value), 1740144)

  jew <- load_colonial_census("cens1911_jews_locality")
  expect_equal(nrow(jew), 68L)
  expect_equal(sum(jew$value), 50467)

  exp14 <- load_colonial_census("expulsions_nationality_1901_1914")
  expect_equal(nrow(exp14), 224L)
  expect_equal(range(exp14$year), c(1901L, 1914L))
  expect_equal(sum(exp14$value[exp14$nationality == "italian"]), 1836)

  v14 <- load_colonial_census("vital_indigenous_1910_1914")
  expect_equal(nrow(v14), 458L)
  expect_equal(range(v14$year), c(1910L, 1914L))
  expect_equal(sum(v14$value[v14$religion == "muslim" & v14$year == 1914L & v14$event == "births"]), 46494)

  v56 <- load_colonial_census("vital_tunisian_1956_governorate")
  expect_equal(nrow(v56), 64L)
  expect_equal(sum(v56$value[v56$population_group == "tunisian_muslim" & v56$event == "births"]), 130540)
  expect_equal(sum(v56$value[v56$population_group == "tunisian_muslim" & v56$event == "deaths"]), 29510)

  tm56 <- load_colonial_census("tunis_mortality_rates_1940_1956")
  expect_equal(nrow(tm56), 108L)
  expect_equal(tm56$value[tm56$period == "1940-44" & tm56$metric == "infant_mortality_rate_per_1000" & tm56$category == "muslim"], 238)
  expect_equal(tm56$value[tm56$period == "1956" & tm56$metric == "infant_mortality_rate_per_1000" & tm56$category == "european"], 45)
})
