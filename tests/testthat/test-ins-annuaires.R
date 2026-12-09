test_that("ins_demographics_annual covers 1995-2021 with valid vital statistics", {
  data("ins_demographics_annual", package = "tncensus")
  expect_s3_class(ins_demographics_annual, "data.frame")
  expect_equal(nrow(ins_demographics_annual), 27L)
  expect_equal(ncol(ins_demographics_annual), 20L)
  expect_equal(ins_demographics_annual$year, 1995L:2021L)

  expect_true(all(ins_demographics_annual$population_thousands > 8500 &
                  ins_demographics_annual$population_thousands < 12500))
  expect_true(all(ins_demographics_annual$births > 150000))
  expect_true(all(ins_demographics_annual$tfr > 1.5 & ins_demographics_annual$tfr < 3.0, na.rm = TRUE))
  expect_true(all(ins_demographics_annual$life_expectancy_total > 70 &
                  ins_demographics_annual$life_expectancy_total < 80))
})
