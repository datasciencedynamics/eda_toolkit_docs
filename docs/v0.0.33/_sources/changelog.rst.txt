.. _changelog:   

.. _target-link:

Changelog
==========

`Version 0.0.33`_
----------------------

.. _Version 0.0.33: https://lshpaner.github.io/eda_toolkit_docs/v0.0.33/index.html

Tests of independence in contingency tables and reliable DataFrame cleanup
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Summary
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

This release adds an optional test of independence to ``contingency_table`` and
fixes how it labels missing values, sorts numbers, and uses memory. It also
reworks ``del_inactive_dataframes`` so it finds the caller's DataFrames by
default, confirms whether deleted DataFrames were actually freed, and can show
when each DataFrame was created and estimate savings from cheaper column types.
One default changed; see ``namespace`` below.

``data_manager.py``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``contingency_table``

- Added ``test=True`` for two columns: a chi-square test of independence
  (Fisher's exact test for a 2x2 table with an expected count below 5), with
  Cramer's V and a strength label, expected counts, and adjusted standardized
  residuals. Returns ``(table, results)`` and prints a plain-language summary
  (``verbose=False`` to silence it).
- The chi-square test uses scipy's defaults, as ``generate_table1`` does: Yates'
  continuity correction on a 2x2 table. Cramer's V uses the uncorrected statistic.
- With ``test=True``, rows with a missing value in either column are left out,
  as in ``generate_table1``. Added ``include_missing=True`` to test them as their
  own category.
- Added ``sort_by=2`` to sort by absolute adjusted residual.
- Missing values are labeled ``"Missing"`` (``missing_label=``) instead of the
  string ``"nan"``.
- Numeric columns sort in numeric order (1, 2, ..., 10) instead of as text.
- Only the requested columns are read; the whole DataFrame is no longer copied
  and converted to strings.

``del_inactive_dataframes``

- **Changed default:** with ``namespace=None``, the function now inspects the
  globals of the code that called it. Previously it inspected eda_toolkit's own
  module and found no DataFrames, so ``del_dataframes=True`` now deletes without
  passing ``namespace=globals()``.
- After deleting, it checks whether each DataFrame and the arrays holding its
  data were freed. A DataFrame still held by a variable, a view, or a cache is
  reported under ``"still_referenced"`` with what holds it.
- ``include_ipython_cache=True`` also clears ``Out``, IPython's hidden cache
  names, the display hook, and the previous cell's result, and in Google Colab
  releases Colab's copy of the last displayed DataFrame.
- Added ``track_dataframes()``, which records the time and cell that created
  each DataFrame in a notebook. The active table gains a ``Created`` column;
  cells guessed from the input history are marked ``(guess)``, and
  ``guess_created=False`` turns guessing off.
- Added ``suggest_dtypes=True`` to estimate savings from cheaper column types
  without converting anything.
- Added ``sort_by`` (``"created"``, ``"size"``, ``"name"``) for the active
  table. ``memory_mode="all"`` also reports available RAM. ``dry_run=True`` works
  without ``del_dataframes=True``.

Documentation and tests
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Updated the ``contingency_table`` and ``del_inactive_dataframes`` reference
  and examples, and documented ``track_dataframes()``.
- Added unit tests for the test of independence, missing-value handling,
  sorting, freed-memory checks, cache release, creation tracking, and column
  type estimates.

`Version 0.0.32`_
----------------------

.. _Version 0.0.32: https://lshpaner.github.io/eda_toolkit_docs/v0.0.32/index.html

Reference line and labeling for empirical QQ plots
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Summary
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

This release fixes how ``distribution_gof_plots`` draws empirical QQ plots
(``qq_type="empirical"``). They now carry a ``y = x`` reference line, are drawn
once, and are labeled meaningfully. Theoretical QQ and CDF plots are unchanged.
All changes are additive; nothing in the released API was removed or renamed.

``plots.py``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``distribution_gof_plots``

- Empirical QQ plots now draw a ``y = x`` reference line when
  ``show_reference=True``, spanning the shared range of both samples.
  Previously only theoretical QQ plots had a reference line.
- Empirical QQ plots are no longer drawn once per entry in ``dist``. Passing
  several distributions previously stacked duplicate copies of the same points.
- Empirical QQ points are no longer labeled with a distribution name (e.g.
  ``"norm"``), since no distribution is fit in empirical mode.
- Added ``label`` to set the legend label for empirical QQ points. Defaults to
  the variable name.

Documentation and tests
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Updated the ``show_reference`` docstring and Notes for empirical mode.
- Added unit tests for the identity line, ``show_reference=False``, single
  drawing across multiple ``dist`` values, and custom labels.

`Version 0.0.31`_
----------------------

.. _Version 0.0.31: https://lshpaner.github.io/eda_toolkit_docs/v0.0.31/index.html

Multiple-comparison adjustment, sample-size maps, missing-value handling, and packaging cleanup
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Summary
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

This release adds p-value adjustment and sample-size reporting to
``flex_corr_matrix``, fixes two long-standing plotting issues, makes
``data_doctor`` safe on columns with missing values, and loosens the
dependency pins so the library installs cleanly against current releases
of the scientific Python stack. All changes are additive; nothing in the
released API was removed or renamed. The minimum Python version remains
``3.8``.

``plots.py``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``flex_corr_matrix``

- Added ``p_adjust`` (``None``, ``"bonferroni"``, ``"fdr_bh"``). The
  correction is computed once per unique pair and runs before
  ``filter_significance``, the stars/mask overlay, and ``return_sig``, so
  every consumer sees adjusted p-values.
- Added ``return_sig`` to return the pairwise p-value matrix as a DataFrame.
- Added ``show_n``, ``return_n``, and ``n_format`` to draw or return the
  pairwise sample sizes behind each coefficient (``"count"`` or
  ``"percent"``). ``show_n`` is a mode switch and is mutually exclusive with
  ``show_significance``.
- Significance computation is decoupled from display, so p-values can be
  returned without drawing the heatmap.

``plot_distributions``

- With ``hue`` set, the seaborn hue legend is preserved as-is instead of
  being relabeled ``"kde"`` for every group.

``data_doctor``

- Missing values in the target feature are excluded from the transform and
  the summary statistics, an ``[info]`` line reports how many were excluded,
  and the new column written back with ``apply_as_new_col_to_df=True`` keeps
  them missing (index-aligned, no length mismatch).
- The cutoff footer is drawn only when ``apply_cutoff=True``.

``data_manager.py``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``save_dataframes_to_excel``

- Table-of-contents links now use the ``internal:`` URL form, which is
  required by ``xlsxwriter`` 3.3 and later and accepted by earlier versions.

``art.py`` and ``__init__.py``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Importing ``eda_toolkit`` no longer overrides the built-in ``help()``.
- New ``about()`` prints the logo and the library overview.
- ``help(eda_toolkit)`` shows the logo and overview only; the module namespace
  is pruned of re-exported third-party names so the listing is no longer the
  entire dependency tree.

Packaging
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Dependencies declare minimum versions only (no upper caps); tested against
  current releases including ``pandas`` 3 and ``numpy`` 2.
- ``plotly`` and ``nbformat`` removed as dependencies (they were never
  imported).
- Added ``CITATION.cff`` with author ORCIDs and a pytest workflow running on
  Python 3.10 through 3.13 (3.8 and 3.9 remain supported; they are no longer
  available on GitHub's ``ubuntu-latest`` runners).
- Repository URLs point at ``datasciencedynamics/eda_toolkit``.

Test suite: 485 tests, 85 percent statement coverage.

`Version 0.0.30`_
----------------------

.. _Version 0.0.30: https://lshpaner.github.io/eda_toolkit_docs/v0.0.30/index.html  

.. _image-filename-saving:

Add full-path ``image_filename`` saving and thousands-separator axis formatting
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Summary
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

This PR lets every plotting function save figures by passing a single full path
through ``image_filename`` (directory and extension included), with no
requirement to also pass ``image_path_png`` / ``image_path_svg``. It also adds
comma grouping to numeric axes so large tick values render as ``40,000``
instead of ``40000``.


There are also three additive options for ``flex_corr_matrix``: a magnitude-based variable
filter (``corr_threshold``), returning the plotted matrix as a DataFrame
(``return_corr``), and suppressing the figure when only the data is wanted
(``show_plot``). All default to no-op values, so existing calls plot and return
``None`` exactly as before. Nothing was removed or renamed.


All changes are additive. Existing call sites that pass ``filename=`` and/or the
``image_path_*`` directory arguments keep working byte-for-byte. Nothing in the
released API was removed or renamed.

Two files change: ``_plot_utils.py`` (shared helpers) and ``plots.py`` (the
public plotting functions).

``_plot_utils.py``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``_save_figure`` **rewritten (backward compatible).**

- Added an ``image_filename`` parameter. The old ``filename`` parameter is kept
  as a legacy alias, so the existing call sites that pass ``filename=`` need no
  edits (``if image_filename is None: image_filename = filename``).
- If ``image_filename`` carries an extension, the figure is saved verbatim to
  that exact path and no directory argument is needed.
- If it has no extension, the old behavior applies: the stem is combined with
  ``image_path_png`` / ``image_path_svg`` to write ``{dir}/{stem}.png|.svg``.
- Output directories are now created automatically via
  ``os.makedirs(..., exist_ok=True)`` instead of erroring on a missing folder.

``_resolve_save_name`` **added.** Centralizes save-name logic for single-file
vs fan-out callers. Single-file callers get the user's exact filename.
Multi-file callers keep the user's directory and extension but substitute the
function's auto-generated stem so the N files stay distinct. A bare name with
no extension is treated as a directory (legacy behavior).

``_apply_thousands(ax, axis="both")`` **added.** Comma-groups numeric tick
labels using ``FuncFormatter(lambda v, _: f"{v:,.10g}")``. The ``.10g`` keeps
decimals intact (``0.25`` stays ``0.25``; only large numbers gain commas). The
caller chooses the axis (``"both"``, ``"x"``, or ``"y"``) because only the
caller knows which of its axes is numeric.

Also: added the ``matplotlib.ticker as mticker`` import, and a docstring typo
fix ("Utilitys" to "Utilities").

``plots.py``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Full-path ``image_filename`` support
""""""""""""""""""""""""""""""""""""""""""""""""""""""

Across the plotting functions, three independent fixes let a full-path
``image_filename`` work on its own:

1. **Validation guards relaxed** (6 functions). The early "filename requires a
   directory" guard now also passes when the filename already has an extension
   (``and not os.path.splitext(image_filename)[1]``).
2. **Save gates fixed** (6 sites). Gates that read
   ``if image_path_png or image_path_svg:`` now also fire on ``image_filename``
   alone, so a full-path filename with no directory no longer silently saves
   nothing. This includes the ``save_plots``-based gates in ``scatter_fit_plot``
   and ``outcome_crosstab_plot``.
3. **Fan-out naming fixed.** Functions that append a per-figure suffix
   (``plot_distributions``, ``box_violin_plot``, ``scatter_fit_plot``,
   ``stacked_crosstab_plot``) previously concatenated the suffix onto the raw
   filename, which corrupted the extension (e.g. ``plot.png_boxplot``). They now
   split the extension off first, append the suffix to the stem, then reattach
   the extension.

``outcome_crosstab_plot`` previously had no ``image_filename`` parameter at all;
it was added, routed through ``_save_figure``, with the legacy ``save_plots``
path left intact.

``stacked_crosstab_plot`` keeps its own ``save_formats`` system.
``image_filename`` was added as an alternate destination that ``save_formats``
(or the filename's own extension) targets without requiring directories. The
legacy ``save_formats`` + directory filtering is unchanged.

Axis formatting
""""""""""""""""""""""""""""""""""""""""""""""""""""""

- **Continuous numeric axes** use ``_apply_thousands``: ``scatter_fit_plot``
  (both axes numeric) and ``box_violin_plot`` (the metric axis only, selected by
  ``rotate_plot`` so categorical group labels are never overwritten).
- **Count axes** use an inline ``:,.0f`` formatter: ``outcome_crosstab_plot``
  count axis, ``grouped_distributions`` count branch, and the ``data_doctor``
  histogram count axis. ``outcome_crosstab_plot`` also commas the ``n=`` counts
  in its legend labels.
- **Percent axes** keep their inline ``:.0%`` formatter.
- ``data_doctor`` keeps its deliberate scientific-notation handler for very
  large x-axis values; the thousands helper is intentionally not applied there
  so it does not override that behavior.
- ``distribution_gof_plots`` is unchanged on formatting; its QQ/CDF axes are
  formatted inside their own ``_qq_plot`` / ``_cdf_exceedance_plot`` helpers.

Minor
""""""""""""""""""""""""""""""""""""""""""""""""""""""

- ``kde_distributions``: deprecation message shortened (cosmetic; still points
  users to ``plot_distributions``).

Backward compatibility
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Legacy ``filename=`` call sites work unchanged via the alias.
- Legacy ``image_path_png`` / ``image_path_svg`` directory saving is unchanged.
- ``stacked_crosstab_plot``'s ``save_formats`` behavior is unchanged.

Two intentional default-on cosmetic changes to be aware of:

- Numeric count and continuous axes now show thousands separators by default on
  the affected functions.
- ``_save_figure`` now creates missing output directories instead of raising.

Testing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Each change was exercised in a sandbox (matplotlib Agg) confirming: legacy
filenames save identically, full-path ``image_filename`` saves with no directory
argument, the previously-crashing suffix-on-extension fan-out cases now save
correctly, and the formatters preserve decimals on continuous axes while leaving
categorical axis labels untouched.

.. code-block:: text

    ______ coverage: platform linux, python 3.12.7-final-0_______


    Name                                     Stmts   Miss  Cover
    ------------------------------------------------------------
    src/eda_toolkit/__init__.py                 19      2    89%
    src/eda_toolkit/_data_manager_utils.py      28      0   100%
    src/eda_toolkit/_plot_utils.py             159     23    86%
    src/eda_toolkit/art.py                      54      3    94%
    src/eda_toolkit/data_manager.py            846     84    90%
    src/eda_toolkit/plots.py                  1253    237    81%
    ------------------------------------------------------------
    TOTAL                                     2359    349    85%


.. _flex-corr-matrix-options:

Add ``corr_threshold``, ``return_corr``, and ``show_plot`` to ``flex_corr_matrix``
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

``corr_threshold``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Filters by correlation magnitude, complementing the p-value filter
``filter_significance``. Drops any variable whose strongest off-diagonal
``|r|`` is below the threshold, so only features correlated with something at or
above it remain. This shrinks the matrix (no orphan rows or blank cells); if
nothing qualifies it raises rather than drawing an empty plot.

It filters variables, not cells: a surviving variable still shows its weaker
correlations against other survivors. The drop runs before the significance
block so p-values and the triangular mask stay aligned with the shrunk matrix.
Requires a number in ``[0, 1]`` or ``None``.

``return_corr``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When ``True``, returns the plotted matrix (after any filtering) as a DataFrame;
return annotation changed ``-> None`` to ``-> Optional[pd.DataFrame]``. Default
``False`` returns ``None``. The returned matrix is the full square; the
triangular mask is display-only and not applied to it.

``show_plot``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Only active when ``return_corr=True``. By default ``return_corr=True``
suppresses the figure and returns data only; ``show_plot=True`` renders it too.
When ``return_corr=False`` the plot always shows and this flag is ignored.

- ``return_corr=False`` (default): plots, returns ``None`` (unchanged).
- ``return_corr=True``, ``show_plot=False`` (default): no plot, returns the
  DataFrame.
- ``return_corr=True``, ``show_plot=True``: plots and returns the DataFrame.

Testing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

New tests cover the ``corr_threshold`` variable-drop and raise-on-empty,
invalid-threshold validation, the ``return_corr`` True/False contract, and
``show_plot`` suppress/draw/ignored-without-return. Existing tests are
unaffected since all three default to no-op.

.. code-block:: text

    __________ coverage: platform linux, python 3.12.7-final-0 ____________
    Name                                     Stmts   Miss  Cover
    ------------------------------------------------------------
    src/eda_toolkit/__init__.py                 19      2    89%
    src/eda_toolkit/_data_manager_utils.py      28      0   100%
    src/eda_toolkit/_plot_utils.py             161     23    86%
    src/eda_toolkit/art.py                      54      3    94%
    src/eda_toolkit/data_manager.py            846     84    90%
    src/eda_toolkit/plots.py                  1266    237    81%
    ------------------------------------------------------------
    TOTAL                                     2374    349    85%


`Version 0.0.29`_
----------------------

.. _Version 0.0.29: https://lshpaner.github.io/eda_toolkit_docs/v0.0.29/index.html

* fix(table1): handle NaN categories in groupby by @lshpaner in https://github.com/datasciencedynamics/eda_toolkit/pull/130
* Fixes https://github.com/datasciencedynamics/eda_toolkit/issues/129: NaN handling in ``generate_table1`` under ``groupby_col``.
* ``value_counts`` loop: NaN-safe ``col_mask`` so ``x = NaN`` rows show correct per-group counts (was ``0 (0.00%)``).
* Categorical loop: all-NaN columns emit a placeholder row instead of being skipped by the crosstab shape check.
* Closes https://github.com/datasciencedynamics/eda_toolkit/issues/129
* **Full Changelog**: https://github.com/datasciencedynamics/eda_toolkit/compare/0.0.28...0.0.29


`Version 0.0.28`_
----------------------

.. _Version 0.0.28: https://lshpaner.github.io/eda_toolkit_docs/v0.0.28/index.html

Summary
^^^^^^^

This PR spans three functions, ``grouped_distributions``,
``generate_table1``, and ``box_violin_plot``, addressing a y-axis
formatting bug, a clinical Table 1 convention fix, a shared helper
signature break, and several new parameters for layout and legend
control.

Bug Fixes
^^^^^^^^^

**grouped_distributions**

- Y-axis showed raw density decimals (e.g., ``0.04``) instead of
  formatted percentages (e.g., ``4%``). Fixed via ``FuncFormatter``
  gated on the new ``pct_format`` parameter.

- Y-axis label always read ``"Percentage"`` regardless of
  ``pct_format`` value. Now reads ``"Density"`` when
  ``pct_format=False``.

**_apply_legend**

- Removing the ``labels`` positional argument broke all existing call
  sites in ``stacked_crosstab_plot`` and other functions. Restored
  ``labels`` as the second positional argument; new parameters appended
  at the end for backward compatibility.

**generate_table1**

- Categorical parent rows (e.g., Gender, Age group) showed
  ``133,768 (100.00%)`` in each group column, the group total as a
  proportion of itself, which is always 100% and meaningless. Parent
  rows now show the group n as a proportion of the total cohort (e.g.,
  ``133,768 (41.43%)``), consistent with standard clinical Table 1
  convention. Child-level value_counts rows are unaffected.

New Parameters
^^^^^^^^^^^^^^

**grouped_distributions**

- ``pct_format`` -- toggles y-axis between percentage and raw density
  display

- ``suptitle`` / ``suptitle_y`` -- figure-level title and vertical
  position control

- ``xlim`` / ``ylim`` -- uniform tuple or per-feature dict for
  per-subplot axis limits

- ``w_pad`` / ``h_pad`` -- subplot spacing via ``tight_layout``

- ``bbox_inches`` / ``dpi`` -- forwarded to ``_save_figure`` for save
  quality control

- ``legend_bbox_to_anchor`` -- external legend anchor placement

- ``legend_ncols`` -- number of legend columns for below-plot legend
  layouts

- ``reverse_legend`` -- reverses handle/label order via
  ``_apply_legend``

**_apply_legend**

- ``bbox_to_anchor`` -- external legend anchor placement

- ``ncols`` -- multi-column legend layout

**box_violin_plot**

- ``suptitle`` / ``suptitle_y`` -- figure-level title and vertical
  position control for the subplot grid only; individual plots are
  unaffected

Edge Case Handling
^^^^^^^^^^^^^^^^^^

- Empty group guard in ``grouped_distributions``: features with fewer
  than 2 non-null observations in either group emit a ``UserWarning``
  and skip that group's density curve rather than crashing on
  ``vals.min()`` / ``vals.max()``.

- ``xlabel`` in ``grouped_distributions`` now wraps with ``text_wrap``
  consistent with subplot titles.

Breaking Changes
^^^^^^^^^^^^^^^^

None. All new parameters have defaults matching prior behavior.


`Version 0.0.27`_
----------------------

.. _Version 0.0.27: https://lshpaner.github.io/eda_toolkit_docs/v0.0.27/index.html

Fix missing thousands separator in continuous "Overall" column of ``generate_table1()``
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Inside ``generate_table1``, the ``make_overall`` helper was formatting mean and SD with ``:.{n}f`` instead of ``:,.{n}f``, so values like
``189664.13`` appeared without commas. Added the ``,`` flag to both format strings. No behavioral change to categorical Overall or any
other column.


`Version 0.0.26`_
----------------------

.. _Version 0.0.26: https://lshpaner.github.io/eda_toolkit_docs/v0.0.26/index.html

Summary
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Adds three enhancements to ``generate_table1`` to improve output correctness and
usability, driven by reviewer feedback on a clinical Table 1. Also removes locally
redefined ``_flag_iqr`` and ``_flag_zscore`` helpers from inside ``detect_outliers``
that were silently shadowing module-level imports.

Motivation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

During peer review of a manuscript using ``generate_table1`` output, several issues
were identified:

- The Overall column for continuous variables was displaying sample counts rather than
  mean (SD), because the Mean and SD columns were being dropped before any combined
  Overall representation was constructed.
- The Overall column for categorical variables was missing percentage values for
  subcategory rows entirely.
- Categorical parent-level group columns (e.g., No Rapid Decline and Rapid Decline)
  were displaying raw counts without percentages, while subcategory rows correctly
  showed ``n (%)``.
- There was no way to control whether subcategory proportions were expressed relative
  to the full cohort or relative to the non-missing count of that variable.

Additionally, ``_flag_iqr`` and ``_flag_zscore`` were already imported from
``_data_manager_utils`` at the top of the file. Local redefinitions inside
``detect_outliers`` were shadowing those imports without any behavioral difference.

Changes
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. ``include_overall`` parameter (default: ``True``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A new ``include_overall: bool = True`` parameter has been added to the function
signature. When ``True``, an Overall column is inserted as the second column in both
``df_continuous`` and ``df_categorical``, positioned immediately after the Variable
column.

- For continuous variables, Overall shows ``mean (SD)`` computed on the full cohort,
  e.g. ``58.06 (16.99)``.
- For categorical parent rows (e.g., ``sex``, ``race_ethnicity_cat``), Overall shows
  the total non-missing count and its proportion relative to the cohort, e.g.
  ``1,187,310 (100.00%)``.
- For categorical subcategory rows (e.g., ``sex = Female``), Overall shows the
  subcategory count and its proportion, e.g. ``659,426 (55.54%)``.

The Overall column is computed in a ``make_overall`` helper function that runs against
the raw ``continuous_parts`` and ``categorical_parts`` lists before ``pd.DataFrame()``
is called. This ensures that Mean and SD are still available as raw floats at the time
Overall is constructed, enabling clean ``f"{mean:.2f} ({sd:.2f})"`` formatting without
parsing already-formatted strings.

After ``format_numeric_cols`` runs, the Overall column is inserted via
``df.insert(1, "Overall", overall_values)``. A guard was added to check
``if not df_continuous.empty`` and ``if not df_categorical.empty`` before calling
``insert``, preventing an ``IndexError`` on Python 3.8 when one DataFrame has zero
rows.

Setting ``include_overall=False`` restores the previous output exactly, so all
existing call sites are unaffected.

2. ``proportion_relative_to_cohort`` parameter (default: ``True``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A new ``proportion_relative_to_cohort: bool = True`` parameter controls the
denominator used when computing ``Proportion (%)`` for categorical subcategory rows
(i.e., rows generated by the ``value_counts=True`` path).

- When ``True`` (default), the denominator is ``total_rows``, representing the full
  cohort size regardless of missingness. This preserves existing behavior and means
  proportions across subcategories of a complete variable sum to 100%.
- When ``False``, the denominator is ``series.notna().sum()``, the number of
  non-missing observations for that variable. This is more interpretable when a
  variable has substantial missingness, since subcategory proportions then reflect the
  distribution among patients with a recorded value rather than being diluted by the
  missing fraction.

This parameter applies only to subcategory rows produced by the ``value_counts`` block.
Parent-level categorical rows and all continuous rows always use ``total_rows`` as
their denominator.

3. Categorical group column formatting fix
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When ``groupby_col`` is specified, the parent-level categorical summary row now shows
``n (%)`` in each group column rather than a raw count. Previously::

    group1_label: ct[g1].sum() if g1 in ct.columns else 0,
    group2_label: ct[g2].sum() if g2 in ct.columns else 0,

This has been replaced with::

    group1_label: (
        f"{ct[g1].sum():,} "
        f"({100 * ct[g1].sum() / (df[groupby_col] == g1).sum():.{decimal_places}f}%)"
        if g1 in ct.columns
        else "0"
    ),
    group2_label: (
        f"{ct[g2].sum():,} "
        f"({100 * ct[g2].sum() / (df[groupby_col] == g2).sum():.{decimal_places}f}%)"
        if g2 in ct.columns
        else "0"
    ),

The percentage denominator is the group size computed as
``(df[groupby_col] == g).sum()``, giving the correct within-group percentage for the
parent variable row.

Additionally, ``group1_label`` and ``group2_label`` were removed from ``int_cols``
inside ``format_numeric_cols``. Previously these were included in the integer
formatting pass, which caused the newly formatted ``n (%)`` strings to be blanked out
since they could not be cast to integer. The group label columns now pass through
``format_numeric_cols`` untouched.

4. Removed duplicate helpers from ``detect_outliers``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Deleted local ``_flag_iqr`` and ``_flag_zscore`` definitions from inside
  ``detect_outliers``.
- Both functions are already imported from ``_data_manager_utils`` at the top of the
  file; the local copies were silently shadowing those imports.
- No behavioral change.

Testing
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- Updated ``test_table1_return_markdown_only`` to reflect the new column order.
  The assertion was changed from ``"| Variable | Type | Mode"`` to
  ``"| Variable | Overall | Type | Mode"``.
- All 396 tests pass with no regressions.

.. code-block:: text

    Name                                     Stmts   Miss  Cover
    ------------------------------------------------------------
    src/eda_toolkit/__init__.py                 19      2    89%
    src/eda_toolkit/_data_manager_utils.py      28      0   100%
    src/eda_toolkit/_plot_utils.py             135     23    83%
    src/eda_toolkit/art.py                      54      3    94%
    src/eda_toolkit/data_manager.py            855     95    89%
    src/eda_toolkit/plots.py                  1203    233    81%
    ------------------------------------------------------------
    TOTAL                                     2294    356    84%

Backward Compatibility
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

All changes are fully backward compatible. ``include_overall=True`` and
``proportion_relative_to_cohort=True`` are the defaults, so existing call sites receive
the improved behavior automatically. Users who want the previous output can pass
``include_overall=False``. The group column formatting fix corrects a bug rather than
changing an intentional behavior, and the helper removal is a no-op at runtime.

`Version 0.0.25`_
----------------------

.. _Version 0.0.25: https://lshpaner.github.io/eda_toolkit_docs/v0.0.25/index.html

Fix: correct *p*-value precision loss in Bonferroni/BH adjustment
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- Previously, *p*-values were rounded before being fed into the multiple comparison correction block, causing small but meaningful errors in adjusted values. Raw *p*-values are now stored as ``_raw_pval`` internally, the correction block reads from those, and a cleanup pass removes the key before DataFrame construction. All rounding is handled consistently via ``decimal_places`` at the formatting stage.

Added new ``normality_tests()`` function to ``eda_toolkit``.
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- Batch normality testing across numeric columns via Shapiro-Wilk, D'Agostino K², and Anderson-Darling
- ``alpha``, ``tests``, ``features``, and ``decimal_places`` parameters
- Shapiro-Wilk auto-skipped for n > 5,000 with printed explanation
- Anderson-Darling uses ``method="interpolate"`` on scipy >= 1.17 for real p-values; falls back to critical value comparison on older scipy
- Returns tidy summary DataFrame with ``Variable``, ``Test``, ``Statistic``, ``P-value``, ``Normal`` columns
- 40 pytest tests added


`Version 0.0.24`_
----------------------

.. _Version 0.0.24: https://lshpaner.github.io/eda_toolkit_docs/v0.0.24/index.html

New Features
^^^^^^^^^^^^^^^^^

- ``detect_outliers()``: New batch outlier detection function supporting
  IQR, Z-score, and Isolation Forest methods with ``groupby``, ``flag_col``,
  ``return_mask``, ``return_bounds``, and ``verbose`` parameters

Enhancements
^^^^^^^^^^^^^^^^^

- ``read_csv_with_progress()``: Added ``chunksize``, ``low_memory``, and ``**kwargs``
  passthrough to ``pd.read_csv``

Bug Fixes
^^^^^^^^^^^^^^^^^

- ``flex_corr_matrix()``: Fixed title misalignment, ``-0.00`` display artifact,
  diagonal now shows ``1.00`` in both stars and mask modes; fixed ``abs()`` stripping
  negative signs from significance annotations
- ``detect_outliers()``: Added ``observed=True`` to ``groupby`` calls to silence
  pandas ``FutureWarning``

Dependency Updates
^^^^^^^^^^^^^^^^^^^

- Removed upper caps on ``matplotlib``, ``scikit-learn``, and ``tqdm`` to prevent
  Colab downgrades

Infrastructure
^^^^^^^^^^^^^^^^^

- ``_data_manager_utils.py``: Extracted ``_flag_iqr`` and ``_flag_zscore`` helpers
-  new pytest tests added across ``detect_outliers``, ``flex_corr_matrix``, and ``read_csv_with_progress``
- README stripped to lean landing page


`Version 0.0.23`_
----------------------

.. _Version 0.0.23: https://lshpaner.github.io/eda_toolkit_docs/v0.0.23/index.html

* enhance ``stacked_crosstab_plot`` params & visuals by @lshpaner in https://github.com/datasciencedynamics/eda_toolkit/pull/119
* fix deps, bump python floor to 3.8 by @lshpaner in https://github.com/datasciencedynamics/eda_toolkit/pull/120
* fix: patch ``box_violin_plot`` bugs and add features by @lshpaner in https://github.com/datasciencedynamics/eda_toolkit/pull/121
* (+) ``read_csv_with_progress`` by @lshpaner in https://github.com/datasciencedynamics/eda_toolkit/pull/122
* enhance ``flex_corr_matrix`` with sig & filters by @lshpaner in https://github.com/datasciencedynamics/eda_toolkit/pull/123
* Fix ``generate_table1`` ls by @lshpaner in https://github.com/datasciencedynamics/eda_toolkit/pull/124
* add ``detect_outliers`` with iqr/zscore/isoforest by @lshpaner in https://github.com/datasciencedynamics/eda_toolkit/pull/125


**Full Changelog**: https://github.com/datasciencedynamics/eda_toolkit/compare/0.0.22...0.0.24


`Version 0.0.22`_
----------------------

.. _Version 0.0.22: https://lshpaner.github.io/eda_toolkit_docs/v0.0.22/index.html

- Renamed ``conditional_histograms`` to ``grouped_distributions``
- Updated SciPy version requirement in ``README``


`Version 0.0.21`_
----------------------

.. _Version 0.0.21: https://lshpaner.github.io/eda_toolkit_docs/v0.0.21/index.html

- Fixed dependency resolution for Python 3.11+ by updating SciPy version constraints.
- Improved compatibility with Google Colab and Python 3.12 environments.
- Updated package acknowledgements and metadata in ``__init__.py``.
- No API changes.


`Version 0.0.20`_
----------------------

.. _Version 0.0.20: https://lshpaner.github.io/eda_toolkit_docs/v0.0.20/index.html

What's Changed
^^^^^^^^^^^^^^^^^^^^

* flexible summarize_combinations sans excel by @lshpaner in https://github.com/lshpaner/eda_toolkit/pull/104
* Groupby imputer by @Oscar-Gil-Data in https://github.com/lshpaner/eda_toolkit/pull/109
* Refactor ``kde_distributions`` and extract density overlay logic into plot utilities by @lshpaner in https://github.com/lshpaner/eda_toolkit/pull/110
* Introduce Enhanced Q-Q Plot Support for Distribution GOF Diagnostics by @lshpaner in https://github.com/lshpaner/eda_toolkit/pull/111
* Add ECDF plot type to data_doctor; add SciPy to requirements by @Oscar-Gil-Data in https://github.com/lshpaner/eda_toolkit/pull/112
* Add conditional histograms and unify figure-saving utilities by @lshpaner in https://github.com/lshpaner/eda_toolkit/pull/114
* DataFrame memory management utility, del_inactive_dataframes by @Oscar-Gil-Data in https://github.com/lshpaner/eda_toolkit/pull/115


**Full Changelog**: https://github.com/lshpaner/eda_toolkit/compare/0.0.19...0.0.20


`Version 0.0.19`_
----------------------

.. _Version 0.0.19: https://lshpaner.github.io/eda_toolkit_docs/v0.0.19/index.html

**Summary**

Refactored ``data_doctor()`` to guarantee index-safe, deterministic feature
transformations and column creation. This release resolves previously observed
row-misalignment issues and improves reliability for both exploratory workflows
and production pipelines.

**Key Changes**

- **Index Preservation**
  All transformation outputs are now explicitly aligned to the original
  DataFrame index, ensuring consistent row-level mapping in all cases.

- **Deterministic Column Creation**
  When writing transformed features back to the DataFrame
  (``apply_as_new_col_to_df=True``), the full dataset is always used.
  Sampling is now restricted to exploratory and plotting modes only.

- **Safe Assignment Logic**
  Replaced ``.values``-based assignments with index-aware reindexing
  to prevent silent row misplacement.

- **Robust Cutoff Handling**
  Replaced ``np.where`` cutoff logic with pandas ``.clip()``,
  preserving index integrity during value bounding.

- **Consistent Transformation Output**
  All transformation results are now returned as ``pd.Series`` objects
  with explicit index preservation.

- **Internal Consistency Checks**
  Added validation to ensure identical input values always produce
  identical transformed outputs across all supported
  ``scale_conversion`` options.

**User Impact**

- Eliminates misaligned or duplicated transformed values.
- Safer feature engineering when writing transformed columns to DataFrames.
- Fully deterministic and reproducible behavior across runs.

**Testing**

- Manually validated all supported ``scale_conversion`` options.
- Verified absence of duplicate transformed values using ``value_counts()``.
- Confirmed correct full-DataFrame column creation behavior.


`Version 0.0.18`_
----------------------

.. _Version 0.0.18: https://lshpaner.github.io/eda_toolkit_docs/v0.0.18/index.html

**What's changed**

1. Thousand-separator support for dynamic group columns
We now include the two group-by columns (e.g. ``<=50K (n = 37,155)`` and ``>50K (n = 11,687)``) in our integer-formatting step. That means any time you run:

.. code:: python

    generate_table1(df, groupby_col="income")
    
2. Automatic pretty-printing with ``TableWrapper``
At the end of ``generate_table1()``, we wrap any returned DataFrame(s) in your existing ``TableWrapper``. Its ``__str__ calls`` ``table1_to_str()``, so a plain:

.. code:: python

    t1 = generate_table1(df, groupby_col="income")
    print(t1)
  

**Why**

- It was confusing that some columns (the group-by counts) weren’t showing commas while everything else did.
- We want *p*-values and group counts to respect the same ``decimal_places`` and thousands-separator rules.
- Wrapping in ``TableWrapper`` means users get pretty output by default when they do ``print()`` or interactive display; no need to remember a ``pretty=True`` flag or manually call ``table1_to_str()``.

**Major Changes**

**Typing and Codebase-Wide Updates**

- Added **full type annotations** to all functions across the following modules:
  - ``data_manager.py``
  - ``plots.py``

- Improved parameter validation and error messages for invalid input types.


**Enhancements to ``generate_table1``**

- **New Parameter**: ``use_welch`` (default ``True``)

  - Allows toggling between **Welch’s t-test** and **Student’s t-test** for continuous variable comparisons across groups.
  - Adds printed output indicating which test is being applied.
  - Add ``drop_columns`` option for markdown export
  - Add ``drop_variables`` option for markdown export
  -  Updated type hints to ``Union[str, List[str]]``
  - Normalized to list using ``isinstance(..., str)`` check

- **Cleaner Logical Flow**:

  - Removed redundant ``elif not groupby_col`` checks.
  - Condensed conditional branches and avoided repeated blocks.

- **Improved Markdown Export Handling**:

  - ``markdown_path`` now supports both ``str`` and ``Path`` objects.
  - Unified and simplified output logic for continuous, categorical, and both types.

- **Return Types Now Explicit**:

  .. code:: python

    Union[pd.DataFrame, Tuple[pd.DataFrame, pd.DataFrame], str, Dict[str, str], Tuple[str, str]]

**Tests and Coverage**

- Updated unit tests to reflect all refactored logic.

- Test coverage now exceeds 80% across core modules (``generate_table1``, ``data_manager.py``, ``plots.py``).

.. code:: text

  ---------- coverage: platform linux, python 3.11.11-final-0 ----------
  Name                              Stmts   Miss  Cover
  -----------------------------------------------------
  src/eda_toolkit/__init__.py          19      2    89%
  src/eda_toolkit/art.py               55      3    95%
  src/eda_toolkit/data_manager.py     468     86    82%
  src/eda_toolkit/plots.py            904    179    80%
  -----------------------------------------------------
  TOTAL                              1446    270    81%






`Version 0.0.17`_
----------------------

.. _Version 0.0.17: https://lshpaner.github.io/eda_toolkit_docs/v0.0.17/index.html

- Changed all instances of the word/term ``grid`` to ``subplots`` where applicable.
- Introduced a new function, ``outcome_crosstab_plot``, which generates crosstab-based stacked bar plots for visualizing the relationship between a binary outcome variable and multiple categorical features. The function supports:

  - Normalized or raw counts
  - Custom label fonts and layout control
  - Flexible color customization (default, list, or column-specific dict)
  - Optional value count or percentage annotations in the legend
  - PNG/SVG export support
  
  This adds a compact, interpretable way to explore variable–outcome relationships during EDA.


`Version 0.0.16`_
----------------------

.. _Version 0.0.16: https://lshpaner.github.io/eda_toolkit_docs/v0.0.16/index.html

* Enhanced Plotting (+) Text Wrap Functionality by @lshpaner in https://github.com/lshpaner/eda_toolkit/pull/82
* added ``sklearn`` import by @lshpaner in https://github.com/lshpaner/eda_toolkit/pull/83
* Changed ``dataframe_columns`` name to ``dataframe_profiler`` by @Oscar-Gil-Data in https://github.com/lshpaner/eda_toolkit/pull/84
* Improve ``plot_3d_pdp`` Function: Fix UnboundLocalError & Update Docstring by @lshpaner in https://github.com/lshpaner/eda_toolkit/pull/85

  * Moved ``plot_2d_pdp`` and ``plot_3d_pdp`` to https://github.com/lshpaner/model_metrics

* Unit Tests LS by @lshpaner in https://github.com/lshpaner/eda_toolkit/pull/86
* Unittests ls by @lshpaner in https://github.com/lshpaner/eda_toolkit/pull/87
* Refactor, Feature Expansion & Test Separation by @lshpaner in https://github.com/lshpaner/eda_toolkit/pull/88
* Add ``include_types`` filter to ``generate_table1()`` by @lshpaner in https://github.com/lshpaner/eda_toolkit/pull/89
* Improve ``generate_table1`` Function for Enhanced Usability and Output Control by @lshpaner in https://github.com/lshpaner/eda_toolkit/pull/90
* Improve formatting of integer columns in Table 1 summary by @lshpaner in https://github.com/lshpaner/eda_toolkit/pull/91
* Fix Pretty Print Regression in ``generate_table1`` by @lshpaner in https://github.com/lshpaner/eda_toolkit/pull/92
* Improve ``generate_table1`` Output Handling and Markdown Logic by @lshpaner in https://github.com/lshpaner/eda_toolkit/pull/93
* Add ``.drop()`` method to ``TableWrapper`` for preserving pretty print by @lshpaner in https://github.com/lshpaner/eda_toolkit/pull/95

**Full Changelog**: https://github.com/lshpaner/eda_toolkit/compare/0.0.15...0.0.16


`Version 0.0.15`_
----------------------

.. _Version 0.0.15: https://lshpaner.github.io/eda_toolkit_docs/v0.0.15/index.html

.. rubric:: Scatter Plot Function Updates
  :class: rubric-large

Avoid In-Place Modification of ``exclude_combinations``
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This addresses an issue where the ``scatter_fit_plot`` function modifies the ``exclude_combinations`` parameter in-place, causing errors when reused in subsequent calls.

- Created a local copy of ``exclude_combinations`` for normalization instead of modifying the input directly:

  .. code-block:: python

     exclude_combinations_normalized = {tuple(sorted(pair)) for pair in exclude_combinations}

Improve Progress Tracking and Resolve Last Plot Saving Issue
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. Separate Progress Bars for Grid Plot:

   - Added a ``tqdm`` progress bar to track the rendering of subplots in the grid.
   - Introduced a second ``tqdm`` progress bar to handle the saving step of the entire grid plot.

2. Fix for Last Plot Saving with ``save_plots="all"``:

   - Ensured individual plots and the grid plot are saved independently without overlap or interference.
   - Addressed an issue where the last individual plot was incorrectly saved or overwritten.

3. Accurate Updates and Feedback:

   - Progress bars now provide clear updates for rendering and saving stages, avoiding any hanging or delays.

Updated ``tqdm`` Saving Logic in ``scatter_fit_plot``
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- Refactored ``tqdm`` progress bar in ``scatter_fit_plot`` to track the overall plot-saving process, covering both individual and grid plots.
- Updated ``tqdm`` progress bar description in ``scatter_fit_plot`` to use universal phrasing: "Saving scatter plot(s)."
- Ensured consistency for singular or multiple plot-saving scenarios in progress tracking.



`Version 0.0.14`_
----------------------

.. _Version 0.0.14: https://lshpaner.github.io/eda_toolkit_docs/v0.0.14/index.html

.. rubric:: Ensure Crosstabs Dictionary is Populated with ``return_dict=True``
  :class: rubric-large

This resolves the issue where the ``stacked_crosstab_plot`` function fails to 
populate and return the crosstabs dictionary (``crosstabs_dict``) when 
``return_dict=True`` and ``output="plots_only"``. The fix ensures that crosstabs 
are always generated when ``return_dict=True``, regardless of the output parameter.

- Always Generate Crosstabs with ``return_dict=True``:

  - Added logic to ensure crosstabs are created and populated in ``crosstabs_dict`` whenever ``return_dict=True``, even if the output parameter is set to ``"plots_only"``.

- Separation of Crosstabs Display from Generation:

  - The generation of crosstabs is now independent of the output parameter.
  - Crosstabs display (``print``) occurs only when output includes ``"both"`` or ``"crosstabs_only"``.

.. rubric:: Enhancements and Fixes for ``scatter_fit_plot`` Function
  :class: rubric-large

This addresses critical issues and introduces key enhancements for the ``scatter_fit_plot`` function. 
These changes aim to improve usability, flexibility, and robustness of the function.

1. Added ``exclude_combinations`` Parameter. Users can now exclude specific variable pairs from being plotted by providing a list of tuples with the combinations to omit.

2. Added ``combinations`` Parameter to ``show_plot``. Users can also now show just the list of combinations that are part of the selection process when ``all_vars=True``.

3. When plotting a single variable pair with ``show_plot="both"``, the function threw an ``AttributeError``. Single-variable pairs are now properly handled.

4. Changed the default value of ``show_plot`` to ``"both"`` to prevent excessive individual plots when handling large variable sets.

5. Fixed Issues with Legend, ``xlim``, and ``ylim``; inputs were not being used; these have been corrected.


.. rubric:: Fix Default Title and Filename Handling in ``flex_corr_matrix``
  :class: rubric-large

This resolves issues in the ``flex_corr_matrix`` function where:

1. No default title was provided when ``title=None``, resulting in missing titles on plots.
2. Saved plot filenames were incorrect, leading to issues like ``.png.png`` when ``title`` was not provided.

The fix ensures that a default title ("Correlation Matrix") is used for both plot display and file saving when no ``title`` 
is explicitly provided. If ``title`` is explicitly set to ``None``, the plot will have no title, 
but the saved filename will still use ``"correlation_matrix"``.

1. If no ``title`` is provided, ``"Correlation Matrix"`` is used as the default for filenames and displayed titles. If ``title=None`` is explicitly passed, no title is displayed on the plot.

2. File names are generated based on the ``title`` or default to ``"correlation_matrix"`` if ``title`` is not provided. Spaces in the ``title`` are replaced with underscores, and special characters like ``:`` are removed to ensure valid filenames.



`Version 0.0.13`_
----------------------

.. _Version 0.0.13: https://lshpaner.github.io/eda_toolkit_docs/v0.0.13/index.html

This version introduces a series of updates and fixes across multiple functions to enhance error handling, improve cross-environment compatibility, streamline usability, and optimize performance. These changes address critical issues, add new features, and ensure consistent behavior in both terminal and notebook environments.

.. rubric:: Add ``ValueError`` for Insufficient Pool Size in ``add_ids`` and Enhance ID Deduplication
  :class: rubric-large

This update enhances the ``add_ids`` function by adding explicit error handling and improving the uniqueness guarantee for generated IDs.

**Key Changes**

- **New** ``ValueError`` **for Insufficient Pool Size**:

  - Calculates the pool size :math:`9 \times 10^{(\text{d} - 1)}` and compares it with the number of rows in the DataFrame.
  - **Behavior**:

    - Throws a ``ValueError`` if ``n_rows > pool_size``.
    - Prints a warning if ``n_rows`` approaches 90% of the pool size, suggesting an increase in digit length.

- **Improved ID Deduplication**:

  - Introduced a set (``unique_ids``) to track generated IDs.
  - IDs are checked against this set to ensure uniqueness before being added to the DataFrame.
  - Prevents collisions by regenerating IDs only for duplicates, minimizing retries and improving performance.


.. rubric:: Enhance ``strip_trailing_period`` to Support Strings and Mixed Data Types
  :class: rubric-large

This update enhances the ``strip_trailing_period`` function to handle trailing periods in both numeric and string values. The updated implementation ensures robustness for columns with mixed data types and gracefully handles special cases like ``NaN``.

**Key Enhancements**

- **Support for Strings with Trailing Periods**:

  - Removes trailing periods from string values, such as ``"123."`` or ``"test."``.

- **Mixed Data Types**:

  - Handles columns containing both numeric and string values seamlessly.

- **Graceful Handling of** ``NaN``:

  - Skips processing for ``NaN`` values, leaving them unchanged.

- **Robust Type Conversion**:

  - Converts numeric strings (e.g., ``"123."``) back to float where applicable.
  - Retains strings if conversion to float is not possible.

.. rubric:: Changes in ``stacked_crosstab_plot``
  :class: rubric-large

Remove ``IPython`` Dependency by Replacing ``display`` with ``print``

This resolves an issue where the ``eda_toolkit`` library required ``IPython`` as a dependency due to the use of ``display(crosstab_df)`` in the ``stacked_crosstab_plot`` function. The dependency caused import failures in environments without ``IPython``, especially in non-Jupyter terminal-based workflows.

**Changes Made**

1. **Replaced** ``display`` with ``print``:
   - The line ``display(crosstab_df)`` was replaced with ``print(crosstab_df)`` to eliminate the need for ``IPython``.

2. **Removed ``IPython`` Import**:
   - The ``from IPython.display import display`` import statement was removed from the codebase.

**Updated Function Behavior**:

- Crosstabs are displayed using ``print``, maintaining functionality in all runtime environments.
- The change ensures no loss in usability or user experience.

**Root Cause and Fix**

The issue arose from reliance on ``IPython.display.display`` for rendering crosstab tables in Jupyter notebooks. Environments without ``IPython`` experienced a ``ModuleNotFoundError``. To address this, the ``display(crosstab_df)`` statement was replaced with ``print(crosstab_df)``.

**Testing**:

- **Jupyter Notebook**: Crosstabs are displayed as plain text via ``print()``, rendered neatly in notebook outputs.
- **Terminal Session**: Crosstabs are printed as expected, ensuring seamless use in terminal-based workflows.

.. rubric:: Add Environment Detection to ``dataframe_columns`` Function
  :class: rubric-large

This enhances the ``dataframe_columns`` function to dynamically adjust its output based on the runtime environment (Jupyter Notebook or terminal).

**Changes Made**

1. **Environment Detection**:

   - Added a check to determine if the function is running in a Jupyter Notebook or terminal:

     ```
     is_notebook_env = "ipykernel" in sys.modules
     ```

2. **Dynamic Output Behavior**:

   - **Terminal Environment**:

     - Returns a plain DataFrame (``result_df``) when running outside of a notebook or when ``return_df=True``.

   - **Jupyter Notebook**:

     - Retains the styled DataFrame functionality when running in a notebook and ``return_df=False``.

3. **Improved Compatibility**:

   - The function now works seamlessly in both terminal and notebook environments without requiring additional dependencies.

.. rubric:: Add ``tqdm`` Progress Bar to ``dataframe_columns`` Function
  :class: rubric-large

This enhances the ``dataframe_columns`` function by incorporating a ``tqdm`` progress bar to track column processing. This is particularly useful for analyzing large DataFrames, providing real-time feedback.

**Changes Made**:

- Wrapped the column processing loop with a ``tqdm`` progress bar:

  .. code-block:: python
    
    for col in tqdm(df.columns, desc="Processing columns"):
    ...

  
.. rubric:: Other Enhancements and Fixes
  :class: rubric-large

- Improved ``save_dataframes_to_excel`` with ``tqdm`` integration.
- Fixed ``plot_2d_pdp`` plot display logic to adhere strictly to the ``plot_type`` parameter.
- Updated project dependencies and added robust environment testing.




`Version 0.0.12`_
----------------------

.. _Version 0.0.12: https://lshpaner.github.io/eda_toolkit_docs/v0.0.12/index.html

.. rubric:: New Features
  :class: rubric-large

- Added ``data_doctor`` function:
  
  A versatile tool designed to facilitate detailed feature analysis, outlier detection, and data transformation within a DataFrame.
  
  **Key Capabilities**:
  
  - **Outlier Detection**:
    
    - Detects and highlights outliers visually using boxplots, histograms, and other visualization options.
    - Allows cutoffs to be applied directly, offering a configurable approach for handling extreme values.
  
  - **Data Transformation**:
    
    - Supports a range of scaling transformations, including absolute, log, square root, min-max, robust, and Box-Cox transformations, among others.
    - Configurable via ``scale_conversion`` and ``scale_conversion_kws`` parameters to customize transformation approaches based on user needs.
  
  - **Visualization Options**:
    
    - Provides flexible visualization choices, including KDE plots, histograms, and box/violin plots.
    - Allows users to specify multiple plot types in a single call (e.g., ``plot_type=["hist", "kde"]``), facilitating comprehensive visual exploration of feature distributions.
  
  - **Customizable Display**:
    
    - Adds text annotations, such as cutoff values, below plots, and enables users to adjust various styling parameters like ``label_fontsize``, ``tick_fontsize``, and ``figsize``.
  
  - **Output Control**:
    
    - Offers options to save plots directly to PNG or SVG formats, with file names reflecting key transformations and cutoff information for easy identification.

.. rubric:: Improvements
  :class: rubric-large

- **Enhanced** ``add_ids`` **function**:
   
  - **Switched to NumPy for Random Seed Handling**:
    
    - Updated from ``random.seed(seed)`` (Python's ``random`` module) to ``np.random.seed(seed)``, providing better control and reproducibility within NumPy’s ecosystem.
  
  - **Improved ID Generation Method**:
    
    - Replaced the previous approach, which used a ``while`` loop and ``random.choice``, with ``np.random.choice`` and vectorized operations, significantly improving efficiency.
  
  - **Enhanced Efficiency**:
    
    - Eliminated the ``while`` loop for unique ID generation, using a vectorized approach with NumPy arrays.
    - Generated the first digit (non-zero) and the remaining digits in a single step with NumPy, reducing computational overhead and enhancing scalability.

  
The updated implementation removes custom logic for ID generation, leveraging NumPy's built-in array operations for a more concise and readable codebase.


`Version 0.0.11`_
----------------------

.. _Version 0.0.11: https://lshpaner.github.io/eda_toolkit_docs/v0.0.11/index.html


**Description**

Fixes a ``TypeError`` in the ``stacked_crosstab_plot`` function when ``save_formats`` is ``None``. The update ensures that ``save_formats`` defaults to an empty list, preventing iteration over a ``NoneType`` object.

**Changes**

- Initializes ``save_formats`` as an empty list if not provided.
- Adds handling for string and tuple input types for ``save_formats``.

**Issue Fixed**

- Resolves ``TypeError`` when ``save_formats`` is ``None``.



`Version 0.0.10`_
----------------------

.. _Version 0.0.10: https://lshpaner.github.io/eda_toolkit_docs/v0.0.10/index.html

**Legend Handling**

- The legend is now displayed only if there are valid legend handles (``len(handles) > 0``) and if ``show_legend`` is set to ``True``.

- The check ``ax.get_legend().remove()`` ensures that unnecessary legends are removed if they are empty or if ``show_legend`` is set to ``False``.

**Error Handling**
- Error handling in the ``except`` block has been enhanced to ensure that any exceptions related to legends or labels are managed properly. The legend handling logic still respects the ``show_legend`` flag even in cases where exceptions occur.

This update prevents empty legend squares from appearing and maintains the intended default behavior of showing legends only when they contain relevant content.


`Version 0.0.9`_
----------------------

.. _Version 0.0.9: https://lshpaner.github.io/eda_toolkit_docs/v0.0.9/index.html

**Bug Fixes and Minor Improvements**

Improved error messages and validation checks across multiple functions to prevent common pitfalls and ensure smoother user experience.

**Visualization Enhancements**

**DataFrame Columns:** Added a ``background_color`` variable to ``dataframe_columns```, 
allowing the user to enter a string representing a color name, or hex value. 
Try/Except on the output, in case the end user has a deprecated version of Pandas, 
where the styler would use ``hide()`` instead of ``hide_index()``. The highlighted 
columns allow for easier null versus unique value analysis.  

The docstring now clearly describes the purpose of the function—analyzing 
DataFrame columns to provide summary statistics.

**Args:**

- The ``df`` argument is specified as a ``pandas.DataFrame``.  

- The ``background_color`` argument is marked as optional, with a brief description of its role.  

- The ``return_df`` argument is also marked as optional, explaining what it controls.    


**Returns:** The return type is specified as ``pandas.DataFrame``, with a clear explanation of the difference based on the ``return_df`` flag.  

**KDE Distribution Plots:** Improved ``kde_distributions()`` with enhanced options for log scaling, mean/median plotting, custom standard deviation lines, and better handling of legends and scientific notation.  

**Scatter Plots:** Enhanced ``scatter_fit_plot()`` with support for hue-based coloring, best fit lines, correlation display, and flexible grid plotting options.  


`Version 0.0.8`_
----------------------

.. _Version 0.0.8: https://lshpaner.github.io/eda_toolkit_docs/v0.0.8/index.html


:class:`stacked_crosstab_plot` 

- **Flexible `save_formats` Input**:
  - `save_formats` now accepts a string, tuple, or list for specifying formats (e.g., `"png"`, `("png", "svg")`, or `["png", "svg"]`).
  - Single strings or tuples are automatically converted to lists for consistent processing.

- **Dynamic Error Handling**:
  - Added checks to ensure a valid path is provided for each format in `save_formats`.
  - Raises a `ValueError` if a format is specified without a corresponding path, with a clear, dynamic error message.

- **Improved Plot Saving Logic**:
  - Updated logic allows saving plots in one format (e.g., only `"png"` or `"svg"`) without requiring the other.
  - Simplified and more intuitive path handling for saving plots.


:class:`plot_3d_pdp`
 
This update introduces several key changes to the `plot_3d_pdp` function, simplifying the function's interface and improving usability, while maintaining the flexibility needed for diverse visualization needs.

**1. Parameter Changes**


- **Removed Parameters:**
  
  - The parameters ``x_label_plotly``, ``y_label_plotly``, and ``z_label_plotly`` have been removed. These parameters previously allowed custom axis labels specifically for the Plotly plot, defaulting to the general ``x_label``, ``y_label``, and ``z_label``. Removing these parameters simplifies the function signature while maintaining flexibility.

- **Default Values for Labels:**

  - The parameters ``x_label``, ``y_label``, and ``z_label`` are now optional, with ``None`` as the default. If not provided, these labels will automatically default to the names of the features in the ``feature_names_list``. This change makes the function more user-friendly, particularly for cases where default labels are sufficient.

- **Changes in Default Values for View Angles:**

  - The default values for camera positioning parameters have been updated: ``horizontal`` is now ``-1.25``, ``depth`` is now ``1.25``, and ``vertical`` is now ``1.25``. These adjustments refine the default 3D view perspective for the Plotly plot, providing a more intuitive starting view.

**2. Plot Generation Logic**

- **Conditionally Checking Labels:**

  - The function now checks whether ``x_label``, ``y_label``, and ``z_label`` are provided. If these are ``None``, the function will automatically assign default labels based on the ``feature_names_list``. This enhancement reduces the need for users to manually specify labels, making the function more adaptive.

- **Camera Position Adjustments:**

  - The camera positions for the Plotly plot are now adjusted by multiplying ``horizontal``, ``depth``, and ``vertical`` by ``zoom_out_factor``. This change allows for more granular control over the 3D view, enhancing the interactivity and flexibility of the Plotly visualizations.

- **Surface Plot Coordinates Adjustments:**

  - The order of the coordinates for the Plotly plot’s surface has been changed from ``ZZ, XX, YY[::-1]`` to ``ZZ, XX, YY``. This adjustment ensures the proper alignment of axes and grids, resulting in more accurate visual representations.

**3. Code Simplifications**

- **Removed Complexity:**

  - By removing the ``x_label_plotly``, ``y_label_plotly``, and ``z_label_plotly`` parameters, the code is now simpler and easier to maintain. This change reduces potential confusion and streamlines the function for users who do not need distinct labels for Matplotlib and Plotly plots.

- **Fallback Mechanism for Grid Values:**

  - The function continues to implement a fallback mechanism when extracting grid values, ensuring compatibility with various versions of scikit-learn. This makes the function robust across different environments.

**4. Style Adjustments**

- **Label Formatting:**

  - The new version consistently uses ``y_label``, ``x_label``, and ``z_label`` for axis labels in the Matplotlib plot, aligning the formatting across different plot types.

- **Color Bar Adjustments:**

  - The color bar configuration in the Matplotlib plot has been slightly adjusted with a shrink value of ``0.6`` and a pad value of ``0.02``. These adjustments result in a more refined visual appearance, particularly in cases where space is limited.

**5. Potential Use Case Differences**

- **Simplified Interface:**

  - The updated function is more streamlined for users who prefer a simplified interface without the need for separate label customizations for Plotly and Matplotlib plots. This makes it easier to use in common scenarios.

- **Less Granular Control:**

  - Users who need more granular control, particularly for presentations or specific formatting, may find the older version more suitable. The removal of the ``*_plotly`` label parameters means that all plots now use the same labels across Matplotlib and Plotly.

**6. Matplotlib Plot Adjustments**

- **Wireframe and Surface Plot Enhancements:**

  - The logic for plotting wireframes and surface plots in Matplotlib remains consistent with previous versions, with subtle enhancements to color and layout management to improve overall aesthetics.

**Summary**

- Version ``0.0.8d`` of the `plot_3d_pdp` function introduces simplifications that reduce the number of parameters and streamline the plotting process. While some customizability has been removed, the function remains flexible enough for most use cases and is easier to use.
- Key updates include adjusted default camera views for 3D plots, removal of Plotly-specific label parameters, and improved automatic labeling and plotting logic.

**Decision Point**

- This update may be especially useful for users who prefer a cleaner and more straightforward interface. However, those requiring detailed customizations may want to continue using the older version, depending on their specific needs.


Version 0.0.8c
------------------------

Version 0.0.8c is a follow-up release to version 0.0.8b. This update includes minor enhancements and refinements based on feedback and additional testing. It serves as an incremental step towards improving the stability and functionality of the toolkit.

**Key Updates in 0.0.8c:**

- **Bug Fixes:** Addressed minor issues identified in version ``0.0.8b`` to ensure smoother performance and better user experience.
- **Additional Testing:** Incorporated further tests to validate the changes introduced in previous versions and to prepare for future stable releases.
- **Refinements:** Made small enhancements to existing features based on user feedback and internal testing results.

**Summary of Changes**

1. New Features & Enhancements

- ``plot_3d_pdp`` Function:
  
  - Added ``show_modebar`` Parameter: Introduced a new boolean parameter, ``show_modebar``, to allow users to toggle the visibility of the mode bar in Plotly interactive plots.
  
  - Custom Margins and Layout Adjustments:
    
    - Added parameters for ``left_margin``, ``right_margin``, and ``top_margin`` to provide users with more control over the plot layout in Plotly.
    
    - Adjusted default values and added options for better customization of the Plotly color bar (``cbar_x``, ``cbar_thickness``) and title positioning (``title_x``, ``title_y``).
  
  - Plotly Configuration:
    
    - Enhanced the configuration options to allow users to enable or disable zoom functionality (``enable_zoom``) in the interactive Plotly plots.
    
    - Updated the code to reflect these new parameters, allowing for greater flexibility in the appearance and interaction with the Plotly plots.
  
  - Error Handling:
    
    - Added input validation for ``html_file_path`` and ``html_file_name`` to ensure these are provided when necessary based on the selected ``plot_type``.

- ``plot_2d_pdp`` Function:
  
  - Introduced ``file_prefix`` Parameter:
    
    - Added a new ``file_prefix`` parameter to allow users to specify a prefix for filenames when saving grid plots. This change streamlines the naming process for saved plots and improves file organization.
  
  - Enhanced Plot Type Flexibility:
    
    - The ``plot_type`` parameter now includes an option to generate both grid and individual plots (``both``). This feature allows users to create a combination of both layout styles in one function call.
    
    - Updated input validation and logic to handle this new option effectively.
  
  - Added ``save_plots`` Parameter:
    
    - Introduced a new parameter, ``save_plots``, to control the saving of plots. Users can specify whether to save all plots, only individual plots, only grid plots, or none.
  
  - Custom Margins and Layout Adjustments:
    
    - Included the ``save_plots`` parameter in the validation process to ensure paths are provided when needed for saving the plots.

2. Documentation Updates

- Docstrings:
  
  - Updated docstrings for both functions to reflect the new parameters and enhancements, providing clearer and more comprehensive guidance for users.
  
  - Detailed the use of new parameters such as ``show_modebar``, ``file_prefix``, ``save_plots``, and others, ensuring that the function documentation is up-to-date with the latest changes.

3. Refactoring & Code Cleanup

- Code Structure:
  
  - Improved the code structure to maintain clarity and readability, particularly around the new functionality.
  
  - Consolidated the layout configuration settings for the Plotly plots into a more flexible and user-friendly format, making it easier for users to customize their plots.


Version 0.0.8b
--------------------------------

Version 0.0.8b is an exact replica of version ``0.0.8a``. The purpose of this 
beta release was to test whether releasing it as the latest version would update 
its status on PyPI to reflect it as the latest release. However, it continues to 
be identified as a pre-release on PyPI.


Version 0.0.8a
--------------------------------

Version 0.0.8a introduces significant enhancements and new features to improve 
the usability and functionality of the EDA Toolkit.

**New Features:**

1. Optional ``file_prefix`` in ``stacked_crosstab_plot`` Function
   
   - The ``stacked_crosstab_plot`` function has been updated to make the ``file_prefix`` argument optional. If the user does not provide a ``file_prefix``, the function will now automatically generate a default prefix based on the ``col`` and ``func_col`` parameters. This change streamlines the process of generating plots by reducing the number of required arguments.
   
   - **Key Improvement:**
     
     - Users can now omit the ``file_prefix`` argument, and the function will still produce appropriately named plot files, enhancing ease of use.
     
     - Backward compatibility is maintained, allowing users who prefer to specify a custom ``file_prefix`` to continue doing so without any issues.

2. **Introduction of 3D and 2D Partial Dependence Plot Functions**
   
   - Two new functions, ``plot_3d_pdp`` and ``plot_2d_pdp``, have been added to the toolkit, expanding the visualization capabilities for machine learning models.
     
     - ``plot_3d_pdp``: Generates 3D partial dependence plots for two features, supporting both static visualizations (using Matplotlib) and interactive plots (using Plotly). The function offers extensive customization options, including labels, color maps, and saving formats.
     
     - ``plot_2d_pdp``: Creates 2D partial dependence plots for specified features with flexible layout options (grid or individual plots) and customization of figure size, font size, and saving formats.
   
   - **Key Features:**
     
     - **Compatibility:** Both functions are compatible with various versions of scikit-learn, ensuring broad usability.
     
     - **Customization:** Extensive options for customizing visual elements, including figure size, font size, and color maps.
     
     - **Interactive 3D Plots:** The ``plot_3d_pdp`` function supports interactive visualizations, providing an enhanced user experience for exploring model predictions in 3D space.

**Impact:**

- These updates improve the user experience by reducing the complexity of function calls and introducing powerful new tools for model interpretation.
- The optional ``file_prefix`` enhancement simplifies plot generation while maintaining the flexibility to define custom filenames.
- The new partial dependence plot functions offer robust visualization options, making it easier to analyze and interpret the influence of specific features in machine learning models.



`Version 0.0.7`_
----------------------

.. _Version 0.0.7: https://lshpaner.github.io/eda_toolkit_docs/v0.0.7/index.html

**Added Function for Customizable Correlation Matrix Visualization**

This release introduces a new function, ``flex_corr_matrix``, which allows users to 
generate both full and upper triangular correlation heatmaps with a high degree 
of customization. The function includes options to annotate the heatmap, save the 
plots, and pass additional parameters to ``seaborn.heatmap()``.

**Summary of Changes**

- **New Function**: ``flex_corr_matrix``.

  - **Functionality**:
    - Generates a correlation heatmap for a given DataFrame.
    - Supports both full and upper triangular correlation matrices based on the ``triangular`` parameter.
    - Allows users to customize various aspects of the plot, including colormap, figure size, axis label rotation, and more.
    - Accepts additional keyword arguments via ``**kwargs`` to pass directly to ``seaborn.heatmap()``.
    - Includes validation to ensure the ``triangular``, ``annot``, and ``save_plots`` parameters are boolean values.
    - Raises an exception if ``save_plots=True`` but neither ``image_path_png`` nor ``image_path_svg`` is specified.

**Usage**

.. code-block:: python

   # Full correlation matrix example
   flex_corr_matrix(df=my_dataframe, triangular=False, cmap="coolwarm", annot=True)

   # Upper triangular correlation matrix example
   flex_corr_matrix(df=my_dataframe, triangular=True, cmap="coolwarm", annot=True)


**Contingency table df to object type**

Convert all columns in the DataFrame to object type to prevent issues with numerical columns.

.. code-block:: python

   df = df.astype(str).fillna("")


`Version 0.0.6`_
----------------------

.. _Version 0.0.6: https://lshpaner.github.io/eda_toolkit_docs/v0.0.6/index.html

**Added validation for Plot Type Parameter in KDE Distributions Function**

This release adds a validation step for the ``plot_type`` parameter in the ``kde_distributions`` function. The allowed values for ``plot_type`` are ``"hist"``, ``"kde"``, and ``"both"``. If an invalid value is provided, the function will now raise a ``ValueError`` with a clear message indicating the accepted values. This change improves the robustness of the function and helps prevent potential errors due to incorrect parameter values.

.. code-block:: python 
   
    # Validate plot_type parameter
    valid_plot_types = ["hist", "kde", "both"]
    if plot_type.lower() not in valid_plot_types:
        raise ValueError(
            f"Invalid plot_type value. Expected one of {valid_plot_types}, "
            f"got '{plot_type}' instead."
        )

`Version 0.0.5`_
----------------------

.. _Version 0.0.5: https://lshpaner.github.io/eda_toolkit_docs/v0.0.5/index.html


**Ensure Consistent Font Size and Text Wrapping Across Plot Elements**

This PR addresses inconsistencies in font sizes and text wrapping across various plot elements in the ``stacked_crosstab_plot`` function. The following updates have been implemented to ensure uniformity and improve the readability of plots:

1. **Title Font Size and Text Wrapping:**
   - Added a ``text_wrap`` parameter to control the wrapping of plot titles.
   - Ensured that title font sizes are consistent with axis label font sizes by explicitly setting the font size using ``ax.set_title()`` after plot generation.

2. **Legend Font Size Consistency:**
   - Incorporated ``label_fontsize`` into the legend font size by directly setting the font size of the legend text using ``plt.setp(legend.get_texts(), fontsize=label_fontsize)``.
   - This ensures that the legend labels are consistent with the title and axis labels.

**Testing**

- Verified that titles now wrap correctly and match the specified ``label_fontsize``.
- Confirmed that legend text scales according to ``label_fontsize``, ensuring consistent font sizes across all plot elements.


Version 0.0.4 
---------------------------

- **Stable release**

  - No new updates to the codebase.
  
  - Updated the project ``description`` variable in ``setup.py`` to re-emphasize key elements of the library.
  
  - Minor README cleanup:
  
    - Added icons for sections that did not have them.


Version 0.0.3 
---------------------------

- **Stable release**

  - Updated logo size, fixed citation title, and made minor README cleanup:

    - Added an additional section for documentation, cleaned up verbiage, moved acknowledgments section before licensing and support.

Version 0.0.2 
---------------------------

- **First stable release**
   - No new updates to the codebase; minimal documentation updates to README and ``setup.py`` files.
   - Added logo, badges, and Zenodo-certified citation to README.

Version 0.0.1rc0 
-------------------------------

- No new updates to the codebase; minimal documentation updates to README and ``setup.py`` files.

Version 0.0.1b0 
-----------------------------

**New Scatter Fit Plot and Additional Updates**

- Added new ``scatter_fit_plot()``, removed unused ``data_types()``, and added comment section headers.

**Added xlim and ylim Inputs to KDE Distribution**

- ``kde_distribution()``:

    - Added ``xlim`` and ``ylim`` inputs to allow users to customize axes limits in ``kde_distribution()``.

**Added xlim and ylim Params to Stacked Crosstab Plot**

- ``stacked_crosstab_plot()``:

    - Added ``xlim`` and ``ylim`` input parameters to ``stacked_crosstab_plot()`` to give users more flexibility in controlling axes limits.

**Added x and y Limits to Box and Violin Plots**

- ``box_violin_plot()``: 

    - Changed function name from ``metrics_box_violin()`` to ``box_violin_plot()``.
    - Added ``xlim`` and ``ylim`` inputs to control x and y-axis limits of ``box_violin_plot()`` (formerly ``metrics_box_violin``).

**Added Ability to Remove Stacks from Plots, Plot All or One at a Time**

**Key Changes**

1. **Plot Type Parameter**
   - ``plot_type``: This parameter allows the user to choose between ``"regular"``, ``"normalized"``, or ``"both"`` plot types.

2. **Remove Stacks Parameter**
   - ``remove_stacks``: This parameter, when set to ``True``, generates a regular bar plot using only the ``col`` parameter instead of a stacked bar plot. It only works when ``plot_type`` is set to "regular". If ``remove_stacks`` is set to ``True`` while ``plot_type`` is anything other than "regular", the function will raise an exception.

**Explanation of Changes**

- **Plot Type Parameter**

  - Provides flexibility to the user, allowing specification of the type of plot to generate:

    - ``"regular"``: Standard bar plot.

    - ``"normalized"``: Normalized bar plot.

    - ``"both"``: Both regular and normalized bar plots.

- **Remove Stacks Parameter**
  - ``remove_stacks``: Generates a regular bar plot using only the ``col`` parameter, removing the stacking of the bars. Applicable only when ``plot_type`` is set to "regular". An exception is raised if used with any other ``plot_type``.

These changes enhance the flexibility and functionality of the ``stacked_crosstab_plot`` function, allowing for more customizable and specific plot generation based on user requirements.

Version 0.0.1b0 
-----------------------------

**Refined KDE Distributions**

**Key Changes**

1. **Alpha Transparency for Histogram Fill**
   - Added a ``fill_alpha`` parameter to control the transparency of the histogram bars' fill color.
   - Default value is ``0.6``. An exception is raised if ``fill=False`` and ``fill_alpha`` is specified.

2. **Custom Font Sizes**
   - Introduced ``label_fontsize`` and ``tick_fontsize`` parameters to control font size of axis labels and tick marks independently.

3. **Scientific Notation Toggle**
   - Added a ``disable_sci_notation`` parameter to enable or disable scientific notation on axes.

4. **Improved Error Handling**
   - Added validation for the ``stat`` parameter to ensure valid options are accepted.
   - Added checks for proper usage of ``fill_alpha`` and ``hist_edgecolor`` when ``fill`` is set to ``False``.

5. **General Enhancements**
   - Updated the function's docstring to reflect new parameters and provide comprehensive guidance on usage.

Version 0.0.1b0 
-----------------------------

**Enhanced KDE Distributions Function**

**Added Parameters**

1. **Grid Figsize and Single Figsize**
   - Control the size of the overall grid figure and individual figures separately.

2. **Hist Color and KDE Color`**
   - Allow customization of histogram and KDE plot colors.

3. **Edge Color**
   - Allows customization of histogram bar edges.

4. **Hue**
   - Allows grouping data by a column.

5. **Fill**
   - Controls whether to fill histogram bars with color.

6. **Y-axis Label`**
   - Customizable y-axis label.

7. **Log-Scaling**
   - Specifies which variables to apply log scale.

8. **Bins and Bin Width**
   - Control the number and width of bins.

9. **``stat``:**
   - Allows different statistics for the histogram (``count``, ``density``, ``frequency``, ``probability``, ``proportion``, ``percent``).

**Improvements**

1. **Validation and Error Handling**
   - Checks for invalid ``log_scale_vars`` and throws a ``ValueError`` if any are found.
   - Throws a ``ValueError`` if ``edgecolor`` is changed while ``fill`` is set to ``False``.
   - Issues a ``PerformanceWarning`` if both ``bins`` and ``binwidth`` are specified, warning of potential performance impacts.

2. **Customizable Y-Axis Label**
   - Allows users to specify custom y-axis labels.

3. **Warning for KDE with Count**
   - Issues a warning if KDE is used with ``stat='count'``, as it may produce misleading plots.

**Updated Function to Ensure Unique IDs and Index Check**

- Ensured that each generated ID in ``add_ids`` starts with a non-zero digit.
- Added a check to verify that the DataFrame index is unique.
- Printed a warning message if duplicate index entries are found.

These changes improve the robustness of the function, ensuring that the IDs generated are always unique and valid, and provide necessary feedback when the DataFrame index is not unique.

**Check for Unique Indices**
- Before generating IDs, the function now checks if the DataFrame index is unique.
- If duplicates are found, a warning is printed along with the list of duplicate index entries.

**Generate Non-Zero Starting IDs**

- The ID generation process is updated to ensure that the first digit of each ID is always non-zero.

**Ensure Unique IDs**

- A set is used to store the generated IDs, ensuring all IDs are unique before adding them to the DataFrame.

**Fix Int Conversion for Numeric Columns, Reset Decimal Places**

- Fixed integer conversion issue for numeric columns when ``decimal_places=0`` in the ``save_dataframes_to_excel`` function.
- Reset ``decimal_places`` default value to ``0``.

These changes ensure correct formatting and avoid errors during conversion.

**Contingency Table Updates**

1. **Error Handling for Columns**
   - Added a check to ensure at least one column is specified.
   - Updated the function to accept a single column as a string or multiple columns as a list.
   - Raised a ``ValueError`` if no columns are provided or if ``cols`` is not correctly specified.

2. **Function Parameters**
   - Changed parameters from ``col1`` and ``col2`` to a single parameter ``cols`` which can be either a string or a list.

3. **Error Handling**
   - Renamed ``SortBy`` to ``sort_by`` to standardize nomenclature.
   - Added a check to ensure ``sort_by`` is either 0 or 1.
   - Raised a ``ValueError`` if ``sort_by`` is not 0 or 1.

5. **Sorting Logic**
   - Updated the sorting logic to handle the new ``cols`` parameter structure.

6. **Handling Categorical Data**
   - Modified code to convert categorical columns to strings to avoid issues with ``fillna("")``.

7. **Handling Missing Values**
   - Added ``df = df.fillna('')`` to fill NA values within the function to account for missing data.

8. **Improved Function Documentation**
   - Updated function documentation to reflect new parameters and error handling.

Version 0.0.1b0 
-----------------------------

**Contingency Table Updates**

- ``fillna('')`` added to output so that null values come through, removed ``'All'`` column name from output, sort options ``0`` and ``1``, updated docstring documentation. Tested successfully on ``Python 3.7.3``.

**Compatibility Enhancement**

1. Added a version check for ``Python 3.7`` and above.

   - Conditional import of ``datetime`` to handle different Python versions.

.. code-block:: python

    if sys.version_info >= (3, 7):
        from datetime import datetime
    else:
        import datetime
