test_that("longitudinal_population covers 1891-2026 across 264 modern delegations", {
  data("longitudinal_population", package = "tncensus")
  expect_s3_class(longitudinal_population, "data.frame")
  expect_equal(ncol(longitudinal_population), 16L)
  expect_equal(length(unique(longitudinal_population$delegation_code)), 264L)

  expected_years <- c(1891L, 1896L, 1901L, 1906L, 1911L, 1921L, 1926L, 1931L, 1936L, 1956L, 2004L, 2014L, 2025L, 2026L)
  expect_setequal(unique(longitudinal_population$year), expected_years)

  expect_true(all(validUTF8(longitudinal_population$delegation_name)))
  expect_true(all(validUTF8(longitudinal_population$delegation_name_ar)))
  expect_true(all(longitudinal_population$total_population >= 0, na.rm = TRUE))

  # 2004 and 2014 should have all 264 delegations
  expect_equal(sum(longitudinal_population$year == 2004L), 264L)
  expect_equal(sum(longitudinal_population$year == 2014L), 264L)
})

test_that("load_variables supports longitudinal and colonial years", {
  v_long <- load_variables(dataset = "longitudinal")
  expect_s3_class(v_long, "data.frame")
  expect_true("total_population" %in% v_long$name)
  expect_equal(load_variables(1926)$dataset[1], "longitudinal")
  expect_equal(load_variables(1956)$dataset[1], "longitudinal")
})

test_that("get_tn_census queries colonial and contemporary waves seamlessly", {
  df_nat <- get_tn_census(
    geography = "national",
    variables = c(pop = "total_population", tunisians = "total_tunisians", europeans = "total_europeans"),
    year = c(1926, 1931, 1936, 1956, 2004, 2014),
    output = "wide"
  )
  expect_equal(nrow(df_nat), 6L)
  expect_true(all(c("pop", "tunisians", "europeans", "year") %in% names(df_nat)))
  expect_true(df_nat$pop[df_nat$year == 2014L] > df_nat$pop[df_nat$year == 1956L])

  df_gov <- get_tn_census(
    geography = "governorate",
    variables = "total_population",
    year = c(1931, 2014),
    output = "tidy"
  )
  expect_true(all(df_gov$year %in% c(1931L, 2014L)))
  expect_equal(unique(df_gov$variable), "total_population")

  df_all <- get_tn_census(geography = "region", year = "all", output = "wide")
  expect_equal(length(unique(df_all$year)), 14L)
})

test_that("get_tn_census attaches sf geometry for colonial-to-modern queries", {
  skip_if_not_installed("sf")
  sf_1956 <- get_tn_census(
    geography = "delegation",
    variables = "total_population",
    year = 1956,
    governorate = "Tunis",
    geometry = TRUE
  )
  expect_s3_class(sf_1956, "sf")
  expect_gte(nrow(sf_1956), 5L)
})
