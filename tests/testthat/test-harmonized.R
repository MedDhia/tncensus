test_that("census_panel has expected dimensions", {
  expect_s3_class(census_panel, "data.frame")
  expect_equal(nrow(census_panel), 281L)
  expect_equal(ncol(census_panel), 144L)
})

test_that("delegation_crosswalk has expected dimensions and match types", {
  expect_s3_class(delegation_crosswalk, "data.frame")
  expect_equal(nrow(delegation_crosswalk), 263L)
  expect_equal(ncol(delegation_crosswalk), 5L)
  expect_true(all(delegation_crosswalk$match_type %in% c("exact", "fuzzy")))
})

test_that("harmonized codebook documents all 45 indicators", {
  expect_s3_class(codebook, "data.frame")
  expect_equal(nrow(codebook), 45L)
  expect_true(all(c("variable", "domain", "label", "unit", "note") %in% names(codebook)))
})

test_that("census_panel_2004_2024 harmonizes 2004, 2014, and 2024 across 264 delegations", {
  data("census_panel_2004_2024", package = "tncensus")
  p <- census_panel_2004_2024
  expect_equal(nrow(p), 264L)
  expect_equal(ncol(p), 62L)
  expect_false(anyDuplicated(p$delegation_code) > 0)
  expect_true(sum(!is.na(p$pct_higher_ed_2004)) >= 263L)
  expect_true(sum(!is.na(p$pct_higher_ed_2014)) >= 263L)
  expect_true(sum(!is.na(p$pct_higher_ed_2024)) >= 262L)
  # 20-year trends: higher ed rose, illiteracy fell, participation in valid % range
  expect_true(mean(p$pct_higher_ed_2024, na.rm = TRUE) > mean(p$pct_higher_ed_2004, na.rm = TRUE) + 5)
  expect_true(mean(p$pct_illiterate_10plus_2024, na.rm = TRUE) < mean(p$pct_illiterate_10plus_2004, na.rm = TRUE) - 4)
  expect_true(all(p$participation_rate_2014 > 20 & p$participation_rate_2014 < 80, na.rm = TRUE))
})
