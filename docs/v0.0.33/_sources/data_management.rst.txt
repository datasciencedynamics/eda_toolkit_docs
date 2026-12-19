.. _data_management:   

.. _target-link:

Data Management Overview
===========================

In any data-driven project, effective management of data is crucial. This 
section provides essential techniques for handling and preparing data to ensure 
consistency, accuracy, and ease of analysis. From directory setup and data 
cleaning to advanced data processing, these methods form the backbone of reliable 
data management. Dive into the following topics to enhance your data handling 
capabilities and streamline your workflow.

Data Management Techniques
===============================

Path directories
------------------

**Ensure that the directory exists. If not, create it.**

.. function:: ensure_directory(path)

    :param path: The path to the directory that needs to be ensured.
    :type path: str

    :returns: None


The ``ensure_directory`` function is a utility designed to facilitate the 
management of directory paths within your project. When working with data 
science projects, it is common to save and load data, images, and other 
artifacts from specific directories. This function helps in making sure that 
these directories exist before any read/write operations are performed. If 
the specified directory does not exist, the function creates it. If it 
already exists, it does nothing, thus preventing any errors related to 
missing directories.


**Implementation Example**

In the example below, we demonstrate how to use the ``ensure_directory`` function 
to verify and create directories as needed. This example sets up paths for data and 
image directories, ensuring they exist before performing any operations that depend on them.

First, we define the base path as the parent directory of the current directory. 
The ``os.pardir`` constant, equivalent to ``"..""``, is used to navigate up one 
directory level. Then, we define paths for the data directory and data output 
directory, both located one level up from the current directory. 


Next, we set paths for the PNG and SVG image directories, located within an 
``images`` folder in the parent directory. Using the ``ensure_directory`` 
function, we then verify that these directories exist. If any of the specified 
directories do not exist, the function creates them.

.. code-block:: python

    from eda_toolkit import ensure_directory 
    import os # import operating system for dir
    

    base_path = os.path.join(os.pardir)

    # Go up one level from 'notebooks' to parent directory, 
    # then into the 'data' folder
    data_path = os.path.join(os.pardir, "data")
    data_output = os.path.join(os.pardir, "data_output")

    # create image paths
    image_path_png = os.path.join(base_path, "images", "png_images")
    image_path_svg = os.path.join(base_path, "images", "svg_images")

    # Use the function to ensure'data' directory exists
    ensure_directory(data_path)
    ensure_directory(data_output)
    ensure_directory(image_path_png)
    ensure_directory(image_path_svg)

**Output**

.. code-block:: python

    Created directory: ../data
    Created directory: ../data_output
    Created directory: ../images/png_images
    Created directory: ../images/svg_images


.. _Adding_Unique_Identifiers:

Reading CSV Files with Progress Bar
------------------------------------

.. function:: read_csv_with_progress(file_path, nrows=None, chunksize=10000, low_memory=False, **kwargs)

   Read a CSV file in chunks with a ``tqdm`` progress bar. Optionally
   limit the number of rows read and pass any additional keyword arguments
   directly to ``pandas.read_csv``.

   :param file_path: Path to the CSV file.
   :type file_path: str

   :param nrows: If specified, limits the number of rows read.
   :type nrows: int, optional

   :param chunksize: Number of rows per chunk. Default is ``10,000``.
   :type chunksize: int, optional

   :param low_memory: If ``False``, disables mixed-type inference for
      better dtype consistency at the cost of higher memory usage.
      Default is ``False``.
   :type low_memory: bool, optional

   :param kwargs: Additional keyword arguments passed to
      ``pandas.read_csv`` (e.g. ``sep``, ``encoding``, ``usecols``,
      ``dtype``, ``skiprows``). Note that ``chunksize`` cannot be passed
      via ``kwargs``; use the explicit parameter instead.

   :returns: DataFrame containing the read data.
   :rtype: pandas.DataFrame

   :raises ValueError: If ``chunksize`` is passed via ``kwargs``.

Example
^^^^^^^

.. code-block:: python

   from eda_toolkit import read_csv_with_progress

   # Basic read
   df = read_csv_with_progress("data/adult_income.csv")

   # Limit rows and pass kwargs
   df = read_csv_with_progress(
       "data/adult_income.csv",
       nrows=10000,
       chunksize=2000,
       usecols=["age", "education", "income"],
       dtype={"age": float},
   )

**Output**

.. code-block:: text

    Reading ../data/adult_income.csv: 100%|██████████| 48842/48842 [00:00<00:00, 922518.72line/s]
    Reading ../data/adult_income.csv: 100%|██████████| 10000/10000 [00:00<00:00, 948594.17line/s]

.. note::

      This function is particularly useful when working with large CSV files
      where a standard ``pandas.read_csv`` call gives no feedback on progress.
      The ``tqdm`` progress bar updates in real time as each chunk is read,
      giving a clear indication of how much of the file has been processed
      and how long remains, especially valuable in notebook environments
      where long-running cells provide no visual feedback by default.
      
Adding Unique Identifiers
--------------------------

**Add a column of unique IDs with a specified number of digits to the DataFrame.**

.. function:: add_ids(df, id_colname="ID", num_digits=9, seed=None, set_as_index=False)

    :param df: The DataFrame to which IDs will be added.
    :type df: pd.DataFrame
    :param id_colname: The name of the new column for the unique IDs. Defaults to ``"ID"``.
    :type id_colname: str, optional
    :param num_digits: The number of digits for the unique IDs. Defaults to ``9``. The first digit will always be non-zero to ensure proper formatting.
    :type num_digits: int, optional
    :param seed: The seed for the random number generator to ensure reproducibility. Defaults to ``None``.
    :type seed: int, optional
    :param set_as_index: If ``True``, the generated ID column will replace the existing index of the DataFrame. Defaults to ``False``.
    :type set_as_index: bool, optional

    :returns: The updated DataFrame with a new column of unique IDs. If ``set_as_index`` is ``True``, the new ID column replaces the existing index.
    :rtype: pd.DataFrame

    :raises ValueError: If the number of rows in the DataFrame exceeds the pool of possible unique IDs for the specified ``num_digits``.

.. admonition:: Notes

    - The function ensures all IDs are unique by resolving potential collisions during generation, even for large datasets.
    - The total pool size of unique IDs is determined by :math:`9 \times 10^{(\text{num\_digits} - 1)}`, since the first digit must be non-zero.
    - Warnings are printed if the number of rows in the DataFrame approaches the pool size of possible unique IDs, recommending increasing ``num_digits``.
    - If ``set_as_index`` is ``False``, the ID column will be added as the first column in the DataFrame.
    - Setting a random seed ensures reproducibility of the generated IDs.

The ``add_ids`` function is used to append a column of unique identifiers with a 
specified number of digits to a given dataframe. This is particularly useful for 
creating unique patient or record IDs in datasets. The function allows you to 
specify a custom column name for the IDs, the number of digits for each ID, and 
optionally set a seed for the random number generator to ensure reproducibility. 
Additionally, you can choose whether to set the new ID column as the index of the 
dataframe.

**Implementation Example**

In the example below, we demonstrate how to use the ``add_ids`` function to add a 
column of unique IDs to a dataframe. We start by importing the necessary libraries 
and creating a sample dataframe. We then use the ``add_ids`` function to generate 
and append a column of unique IDs with a specified number of digits to the dataframe.

First, we import the pandas library and the ``add_ids`` function from the ``eda_toolkit``. 
Then, we create a sample dataframe with some data. We call the ``add_ids`` function, 
specifying the dataframe, the column name for the IDs, the number of digits for 
each ID, a seed for reproducibility, and whether to set the new ID column as the 
index. The function generates unique IDs for each row and adds them as the first 
column in the dataframe.

.. code-block:: python

    from eda_toolkit import add_ids

    # Add a column of unique IDs with 9 digits and call it "census_id"
    df = add_ids(
        df=df,
        id_colname="census_id",
        num_digits=9,
        seed=111,
        set_as_index=True, 
    )

**Output**

`First 5 Rows of Census Income Data (Adapted from Kohavi, 1996, UCI Machine Learning Repository)` [1]_

.. code-block:: bash

    DataFrame index is unique.

.. raw:: html

    <style type="text/css">
    .tg-wrap {
      width: 100%;
      overflow-x: auto;
      -webkit-overflow-scrolling: touch;
    }
    .tg  {border-collapse:collapse;border-spacing:0;margin:0px auto;}
    .tg td{border-color:black;border-style:solid;border-width:1px;font-family:monospace, sans-serif;font-size:11px;
      overflow:hidden;padding:0px 5px;word-break:normal;}
    .tg th{border-color:black;border-style:solid;border-width:1px;font-family:monospace, sans-serif;font-size:11px;
      font-weight:normal;overflow:hidden;padding:0px 5px;word-break:normal;}
    .tg .tg-zv4m{border-color:#ffffff;text-align:left;vertical-align:top}
    .tg .tg-8jgo{border-color:#ffffff;text-align:center;vertical-align:top}
    .tg .tg-aw21{border-color:#ffffff;font-weight:bold;text-align:center;vertical-align:top}
    </style>
    <div class="tg-wrap">
    <table class="tg">
      <thead>
        <tr>
          <th class="tg-zv4m"></th>
          <th class="tg-aw21">age</th>
          <th class="tg-aw21">workclass</th>
          <th class="tg-aw21">fnlwgt</th>
          <th class="tg-aw21">education</th>
          <th class="tg-aw21">education-num</th>
          <th class="tg-aw21">marital-status</th>
          <th class="tg-aw21">occupation</th>
          <th class="tg-aw21">relationship</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td class="tg-aw21">census_id</td>
          <td class="tg-8jgo"></td>
          <td class="tg-8jgo"></td>
          <td class="tg-8jgo"></td>
          <td class="tg-8jgo"></td>
          <td class="tg-8jgo"></td>
          <td class="tg-8jgo"></td>
          <td class="tg-8jgo"></td>
          <td class="tg-8jgo"></td>
        </tr>
        <tr>
          <td class="tg-zv4m">582248222</td>
          <td class="tg-8jgo">39</td>
          <td class="tg-8jgo">State-gov</td>
          <td class="tg-8jgo">77516</td>
          <td class="tg-8jgo">Bachelors</td>
          <td class="tg-8jgo">13</td>
          <td class="tg-8jgo">Never-married</td>
          <td class="tg-8jgo">Adm-clerical</td>
          <td class="tg-8jgo">Not-in-family</td>
        </tr>
        <tr>
          <td class="tg-zv4m">561810758</td>
          <td class="tg-8jgo">50</td>
          <td class="tg-8jgo">Self-emp-not-inc</td>
          <td class="tg-8jgo">83311</td>
          <td class="tg-8jgo">Bachelors</td>
          <td class="tg-8jgo">13</td>
          <td class="tg-8jgo">Married-civ-spouse</td>
          <td class="tg-8jgo">Exec-managerial</td>
          <td class="tg-8jgo">Husband</td>
        </tr>
        <tr>
          <td class="tg-zv4m">598098459</td>
          <td class="tg-8jgo">38</td>
          <td class="tg-8jgo">Private</td>
          <td class="tg-8jgo">215646</td>
          <td class="tg-8jgo">HS-grad</td>
          <td class="tg-8jgo">9</td>
          <td class="tg-8jgo">Divorced</td>
          <td class="tg-8jgo">Handlers-cleaners</td>
          <td class="tg-8jgo">Not-in-family</td>
        </tr>
        <tr>
          <td class="tg-zv4m">776705221</td>
          <td class="tg-8jgo">53</td>
          <td class="tg-8jgo">Private</td>
          <td class="tg-8jgo">234721</td>
          <td class="tg-8jgo">11th</td>
          <td class="tg-8jgo">7</td>
          <td class="tg-8jgo">Married-civ-spouse</td>
          <td class="tg-8jgo">Handlers-cleaners</td>
          <td class="tg-8jgo">Husband</td>
        </tr>
        <tr>
          <td class="tg-zv4m">479262902</td>
          <td class="tg-8jgo">28</td>
          <td class="tg-8jgo">Private</td>
          <td class="tg-8jgo">338409</td>
          <td class="tg-8jgo">Bachelors</td>
          <td class="tg-8jgo">13</td>
          <td class="tg-8jgo">Married-civ-spouse</td>
          <td class="tg-8jgo">Prof-specialty</td>
          <td class="tg-8jgo">Wife</td>
        </tr>
      </tbody>
    </table>
    </div>


\


Trailing Period Removal
-------------------------

**Strip the trailing period from values in a specified column of a DataFrame, if present.**

.. function:: strip_trailing_period(df, column_name)

    :param df: The DataFrame containing the column to be processed.
    :type df: pd.DataFrame
    :param column_name: The name of the column containing values with potential trailing periods.
    :type column_name: str

    :returns: The updated DataFrame with trailing periods removed from the specified column.
    :rtype: pd.DataFrame

    :raises ValueError: If the specified ``column_name`` does not exist in the DataFrame, pandas will raise a ``ValueError``.

.. admonition:: Notes:

    - For string values, trailing periods are stripped directly.
    - For numeric values represented as strings (e.g., ``"1234."``), the trailing period is removed, and the value is converted back to a numeric type if possible.
    - ``NaN`` values are preserved and remain unprocessed.
    - Non-string and non-numeric types are returned as-is.


The ``strip_trailing_period`` function is designed to remove trailing periods 
from float values in a specified column of a DataFrame. This can be particularly 
useful when dealing with data that has been inconsistently formatted, ensuring 
that all float values are correctly represented.


**Implementation Example**

In the example below, we demonstrate how to use the ``strip_trailing_period`` function to clean a 
column in a DataFrame. We start by importing the necessary libraries and creating a sample DataFrame. 
We then use the ``strip_trailing_period`` function to remove any trailing periods from the specified column.

.. code-block:: python

    from eda_toolkit import strip_trailing_period

    # Create a sample dataframe with trailing periods in some values
    data = {
        "values": [1.0, 2.0, 3.0, 4.0, 5.0, 6.],
    }
    df = pd.DataFrame(data)

    # Remove trailing periods from the 'values' column
    df = strip_trailing_period(df=df, column_name="values")


**Output**

`First 6 Rows of Data Before and After Removing Trailing Periods (Adapted from Example)`

.. raw:: html

    <table>
        <tr>
            <td style="padding-right: 10px; font-family: Arial; font-size: 14px;">

                <strong>Before:</strong>

                <table border="1" style="width: 150px; text-align: center; font-family: Arial; font-size: 14px;">
                    <tr>
                        <th>Index</th>
                        <th>Value</th>
                    </tr>
                    <tr>
                        <td>0</td>
                        <td>1.0</td>
                    </tr>
                    <tr>
                        <td>1</td>
                        <td>2.0</td>
                    </tr>
                    <tr>
                        <td>2</td>
                        <td>3.0</td>
                    </tr>
                    <tr>
                        <td>3</td>
                        <td>4.0</td>
                    </tr>
                    <tr>
                        <td>4</td>
                        <td>5.0</td>
                    </tr>
                    <tr style="background-color: #FFCCCC;">
                        <td>5</td>
                        <td>6.</td>
                    </tr>
                </table>

            </td>
            <td style="padding-left: 10px; font-family: Arial; font-size: 14px;">

                <strong>After:</strong>

                <table border="1" style="width: 150px; text-align: center; font-family: Arial; font-size: 14px;">
                    <tr>
                        <th>Index</th>
                        <th>Value</th>
                    </tr>
                    <tr>
                        <td>0</td>
                        <td>1.0</td>
                    </tr>
                    <tr>
                        <td>1</td>
                        <td>2.0</td>
                    </tr>
                    <tr>
                        <td>2</td>
                        <td>3.0</td>
                    </tr>
                    <tr>
                        <td>3</td>
                        <td>4.0</td>
                    </tr>
                    <tr>
                        <td>4</td>
                        <td>5.0</td>
                    </tr>
                    <tr style="background-color: #FFCCCC;">
                        <td>5</td>
                        <td>6.0</td>
                    </tr>
                </table>

            </td>
        </tr>
    </table>


\

.. note:: 
    
    The last row shows 6 as an ``int`` with a trailing period with its conversion to ``float``.


\

Standardized Dates
-------------------

**Parse and standardize date strings based on the provided rule.**

.. function:: parse_date_with_rule(date_str)

    This function takes a date string and standardizes it to the ``ISO 8601`` format
    (``YYYY-MM-DD``). It assumes dates are provided in either **day/month/year** or
    **month/day/year** format. The function first checks if the first part of the
    date string (day or month) is greater than 12, which unambiguously indicates
    a **day/month/year** format. If the first part is 12 or less, the function
    attempts to parse the date as **month/day/year**, falling back to **day/month/year**
    if the former raises a ``ValueError`` due to an impossible date (e.g., month
    being greater than 12).

    :param date_str: A date string to be standardized.
    :type date_str: str

    :returns: A standardized date string in the format ``YYYY-MM-DD``.
    :rtype: str

    :raises ValueError: If ``date_str`` is in an unrecognized format or if the function
                        cannot parse the date.


**Implementation Example**

In the example below, we demonstrate how to use the ``parse_date_with_rule`` 
function to standardize date strings. We start by importing the necessary library 
and creating a sample list of date strings. We then use the ``parse_date_with_rule`` 
function to parse and standardize each date string to the ``ISO 8601`` format.

.. code-block:: python

    from eda_toolkit import parse_date_with_rule

    date_strings = ["15/04/2021", "04/15/2021", "01/12/2020", "12/01/2020"]

    standardized_dates = [parse_date_with_rule(date) for date in date_strings]

    print(standardized_dates)

**Output**

.. code-block:: python

    ['2021-04-15', '2021-04-15', '2020-12-01', '2020-01-12']



.. important:: 
    
    In the next example, we demonstrate how to apply the ``parse_date_with_rule`` 
    function to a DataFrame column containing date strings using the ``.apply()`` method. 
    This is particularly useful when you need to standardize date formats across an 
    entire column in a DataFrame.

.. code-block:: python

    # Creating the DataFrame
    data = {
        "date_column": [
            "31/12/2021",
            "01/01/2022",
            "12/31/2021",
            "13/02/2022",
            "07/04/2022",
        ],
        "name": ["Alice", "Bob", "Charlie", "David", "Eve"],
        "amount": [100.0, 150.5, 200.75, 250.25, 300.0],
    }

    df = pd.DataFrame(data)

    # Apply the function to the DataFrame column
    df["standardized_date"] = df["date_column"].apply(parse_date_with_rule)

    print(df)

**Output**

.. code-block:: text

       date_column     name  amount standardized_date
    0   31/12/2021    Alice  100.00        2021-12-31
    1   01/01/2022      Bob  150.50        2022-01-01
    2   12/31/2021  Charlie  200.75        2021-12-31
    3   13/02/2022    David  250.25        2022-02-13
    4   07/04/2022      Eve  300.00        2022-04-07



Normality Tests
----------------

For a theoretical treatment of the Shapiro-Wilk, D'Agostino K², and
Anderson-Darling tests including the underlying formulas and a
side-by-side comparison see :ref:`normality_tests_theory`.

.. function:: normality_tests(df, features=None, alpha=0.05, tests=None, decimal_places=6)

   Run batch normality tests across numeric columns of a DataFrame.
   Applies Shapiro-Wilk, D'Agostino K², and/or Anderson-Darling tests
   to each specified feature and returns a summary DataFrame with test
   statistics, p-values, and a pass/fail determination at the given
   significance level.

   :param df: The DataFrame to analyze.
   :type df: pandas.DataFrame

   :param features: List of numeric column names to test. If ``None``,
      all numeric columns are used.
   :type features: list of str, optional

   :param alpha: Significance level for the pass/fail determination.
      A feature is considered normally distributed (``True``) if the
      p-value exceeds ``alpha``. For Anderson-Darling, the test
      statistic is compared to the critical value at the significance
      level closest to ``alpha``. Default is ``0.05``.
   :type alpha: float, optional

   :param tests: List of tests to run. Options are ``"shapiro"``,
      ``"dagostino"``, and ``"anderson"``. Defaults to all three if
      not specified.
   :type tests: list of str, optional

   :param decimal_places: Number of decimal places to round the
      ``Statistic`` and ``P-value`` columns in the returned summary
      DataFrame. Default is ``6``.
   :type decimal_places: int, optional

   :returns:
      A summary DataFrame with columns ``Variable``, ``Test``,
      ``Statistic``, ``P-value``, and ``Normal``.

      - ``P-value`` for Anderson-Darling is interpolated from
        pre-calculated tables when scipy >= 1.17 is installed.
        On older scipy versions, ``"-"`` is shown and pass/fail is
        determined by comparing the statistic against the critical
        value at ``alpha``.
      - Shapiro-Wilk is skipped for features with n > 5,000. Affected
        rows show ``"-"`` in all fields and a note is printed to the
        console.
      - ``Normal`` is ``True`` if the feature passes the normality
        test at the given ``alpha``, ``False`` otherwise.

   :rtype: pandas.DataFrame

   :raises ValueError: If ``alpha`` is not between 0 and 1.
   :raises ValueError: If any value in ``tests`` is not one of
      ``"shapiro"``, ``"dagostino"``, or ``"anderson"``.
   :raises ValueError: If no numeric features are found.

   .. note::

      - Shapiro-Wilk was designed for small samples and is most
        reliable for n < 5,000. At large n, even trivially small
        deviations from normality cause rejection, a phenomenon
        known as the large sample problem. Use D'Agostino K² or
        Anderson-Darling for large datasets.
      - D'Agostino K² tests for departures from normality via
        skewness and kurtosis jointly and is better suited for
        larger samples (n ≥ 8).
      - Anderson-Darling requires a minimum of 3 observations.
        Pass/fail on older scipy versions is determined by comparing
        the test statistic against the critical value at the
        significance level closest to ``alpha`` from the set
        ``[15%, 10%, 5%, 2.5%, 1%]``.
      - NaN values are dropped per feature before testing.
      - Results are sorted by ``Variable`` then ``Test``.


.. rubric:: Implementation Examples
    :class: rubric-large

Example 1: All Three Tests on Numeric Features
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

   from eda_toolkit import normality_tests

   summary = normality_tests(df)
   print(summary)

**Output**

.. code-block:: text

    Note: Shapiro-Wilk was skipped for: age, capital-gain, capital-loss, 
    census_id, education-num, fnlwgt, hours-per-week
    Reason: n > 5,000. The test is unreliable at large n
    — even trivial deviations cause rejection.
    Use D'Agostino K² or Anderson-Darling instead.

              Variable              Test   Statistic P-value Normal
    0              age  Anderson-Darling    360.3992       -  False
    1              age     D'Agostino K²   2297.7388     0.0  False
    2              age      Shapiro-Wilk           -       -      -
    3     capital-gain  Anderson-Darling  15742.7739       -  False
    4     capital-gain     D'Agostino K²   82380.708     0.0  False
    5     capital-gain      Shapiro-Wilk           -       -      -
    6     capital-loss  Anderson-Darling  17487.0774       -  False
    7     capital-loss     D'Agostino K²  43751.6371     0.0  False
    8     capital-loss      Shapiro-Wilk           -       -      -
    9        census_id  Anderson-Darling    524.4184       -  False
    10       census_id     D'Agostino K²  39324.1803     0.0  False
    11       census_id      Shapiro-Wilk           -       -      -
    12   education-num  Anderson-Darling   1656.4921       -  False
    13   education-num     D'Agostino K²   1250.5686     0.0  False
    14   education-num      Shapiro-Wilk           -       -      -
    15          fnlwgt  Anderson-Darling    573.8888       -  False
    16          fnlwgt     D'Agostino K²  15801.4515     0.0  False
    17          fnlwgt      Shapiro-Wilk           -       -      -
    18  hours-per-week  Anderson-Darling   2658.0842       -  False
    19  hours-per-week     D'Agostino K²   3839.2537     0.0  False
    20  hours-per-week      Shapiro-Wilk           -       -      -


Example 2: All Three Tests on Numeric Features
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

   from eda_toolkit import normality_tests

   summary = normality_tests(
       df,
       features=["age", "capital-gain", "hours-per-week"],
   )
   print(summary)

**Output**

.. code-block:: text

    Note: Shapiro-Wilk was skipped for: age, capital-gain, hours-per-week
    Reason: n > 5,000. The test is unreliable at large n
    — even trivial deviations cause rejection.
    Use D'Agostino K² or Anderson-Darling instead.

             Variable              Test     Statistic P-value Normal
    0             age  Anderson-Darling    360.399195       -  False
    1             age     D'Agostino K²   2297.738804     0.0  False
    2             age      Shapiro-Wilk             -       -      -
    3    capital-gain  Anderson-Darling  15742.773884       -  False
    4    capital-gain     D'Agostino K²  82380.708015     0.0  False
    5    capital-gain      Shapiro-Wilk             -       -      -
    6  hours-per-week  Anderson-Darling   2658.084159       -  False
    7  hours-per-week     D'Agostino K²   3839.253695     0.0  False
    8  hours-per-week      Shapiro-Wilk             -       -      -


Example 3: Specific Tests and Custom Alpha
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

   from eda_toolkit import normality_tests
   
   summary = normality_tests(
       df,
       features=["age", "capital-gain", "hours-per-week"],
       tests=["shapiro", "dagostino"],
       alpha=0.01,
       decimal_places=4,
   )
   print(summary)


**Output**

.. code-block:: text

    Note: Shapiro-Wilk was skipped for: age, capital-gain, hours-per-week
    Reason: n > 5,000. The test is unreliable at large n
    — even trivial deviations cause rejection.
    Use D'Agostino K² or Anderson-Darling instead.

             Variable           Test  Statistic P-value Normal
    0             age  D'Agostino K²  2297.7388     0.0  False
    1             age   Shapiro-Wilk          -       -      -
    2    capital-gain  D'Agostino K²  82380.708     0.0  False
    3    capital-gain   Shapiro-Wilk          -       -      -
    4  hours-per-week  D'Agostino K²  3839.2537     0.0  False
    5  hours-per-week   Shapiro-Wilk          -       -      -


Example 4: Small Dataset Where Shapiro-Wilk Runs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

On datasets with fewer than 5,000 rows, Shapiro-Wilk runs normally
and returns a p-value alongside the other tests.

.. code-block:: python

   from eda_toolkit import normality_tests
   
   summary = normality_tests(
       df_small,
       features=["bmi", "age", "blood_pressure"],
       tests=["shapiro", "anderson"],
       alpha=0.05,
   )
   print(summary)

**Output**

.. code-block:: text

      Variable              Test  Statistic P-value  Normal
    0      age  Anderson-Darling   3.513461       -   False
    1      age      Shapiro-Wilk   0.964522     0.0   False



Outlier Detection
-------------------

For a theoretical treatment of the Z-score, IQR, and Isolation Forest methods, 
including the underlying formulas and a side-by-side comparison see
:ref:`outlier_detection_theory`.
 
.. function:: detect_outliers(df, features=None, method="iqr", threshold=1.5, contamination=0.05, return_mask=False, return_bounds=False, flag_col=None, groupby=None, verbose=False)
 
   Detect outliers in numeric columns of a DataFrame using IQR, Z-score,
   or Isolation Forest methods. Returns a summary DataFrame with outlier
   counts, percentages, and bounds per feature.
 
   :param df: Input DataFrame to analyze for outliers.
   :type df: pandas.DataFrame
 
   :param features: List of numeric column names to check. If ``None``,
      all numeric columns are used.
   :type features: list of str, optional
 
   :param method: Outlier detection method. Options are ``"iqr"``,
      ``"zscore"``, or ``"isoforest"``.
   :type method: str, optional
 
   :param threshold: IQR multiplier (e.g. ``1.5`` for Tukey fences,
      ``3.0`` for extreme outliers) or absolute Z-score cutoff.
      Ignored when ``method="isoforest"``.
   :type threshold: float, optional
 
   :param contamination: Expected proportion of outliers. Only used when
      ``method="isoforest"``. Must be between 0 and 0.5.
   :type contamination: float, optional
 
   :param return_mask: If ``True``, also returns a boolean DataFrame
      aligned to the input where ``True`` indicates an outlier.
   :type return_mask: bool, optional
 
   :param return_bounds: If ``True``, also returns a dictionary mapping
      each feature to a ``(lower_bound, upper_bound)`` tuple. Bounds are
      ``"N/A"`` when ``method="isoforest"``. Values can be passed directly
      to :func:`data_doctor` as ``lower_cutoff`` / ``upper_cutoff``.
   :type return_bounds: bool, optional
 
   :param flag_col: If provided, adds a boolean column with this name to
      ``df`` (in place) that is ``True`` for any row where at least one
      feature is flagged as an outlier.
   :type flag_col: str, optional
 
   :param groupby: If provided, outlier detection is performed within each
      group of this column rather than across the full dataset.
   :type groupby: str, optional
 
   :param verbose: If ``True``, prints a formatted ASCII summary report
      to the console. When no structured returns are requested, the
      function returns ``None`` to suppress Jupyter auto-display.
   :type verbose: bool, optional
 
   :returns:
      - Default: summary ``DataFrame`` with columns ``Variable``,
        ``Outlier (n)``, ``Outlier (%)``, ``Lower Bound``, ``Upper Bound``
      - ``return_mask=True``: ``(summary, mask)``
      - ``return_bounds=True``: ``(summary, bounds)``
      - ``return_mask=True, return_bounds=True``: ``(summary, mask, bounds)``
      - ``verbose=True`` with no other return flags: ``None``
 
   :rtype: pandas.DataFrame or tuple or None
 
   :raises ValueError: If ``method`` is not one of ``"iqr"``,
      ``"zscore"``, or ``"isoforest"``.
   :raises ValueError: If ``threshold`` is not a positive number.
   :raises ValueError: If ``contamination`` is not between 0 and 0.5.
   :raises ValueError: If ``groupby`` column is not found in the DataFrame.
   :raises ValueError: If no numeric features are found.
 
   .. note::
 
      - Rows with ``NaN`` in a feature are excluded from detection and
        never flagged as outliers.
      - When ``groupby`` is specified, bounds are computed per group.
        This is particularly useful for clinical datasets where
        distributions differ meaningfully by cohort or age group.
      - Use ``Lower Bound`` and ``Upper Bound`` from the summary or the
        ``bounds`` dict directly as inputs to :func:`data_doctor` for
        feature-level transformation and treatment.

.. rubric:: Implementation Examples
    :class: rubric-large

Example 1: Basic IQR outlier detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python
 
   from eda_toolkit import detect_outliers
 
   summary = detect_outliers(
       df,
       features=["age", "capital-gain", "hours-per-week"],
       method="iqr",
       threshold=1.5,
   )
   print(summary)
 

**Output**

.. code-block:: text

             Variable  Outlier (n)  Outlier (%)  Lower Bound  Upper Bound
    0  hours-per-week        13496        27.63         32.5         52.5
    1    capital-gain         4035         8.26          0.0          0.0
    2             age          216         0.44         -2.0         78.0

 
Example 2: Within-group detection using ``groupby``
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python
 
   summary = detect_outliers(
       df,
       features=["age", "hours-per-week"],
       method="iqr",
       groupby="education",
   )
   print(summary)

**Output**

.. code-block:: text

             Variable  Outlier (n)  Outlier (%)  Lower Bound  Upper Bound
    0  hours-per-week        11282        23.10        -10.0         77.5
    1             age          239         0.49        -23.0        101.0

Example 3: Z-Score Outlier Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Z-score method flags observations that deviate from the mean by more
than a specified number of standard deviations. 

.. code-block:: python

    print("Z-score: threshold=3.0")
    summary_z = detect_outliers(
        df,
        features=numeric_features,
        method="zscore",
        threshold=3.0,
    )
    print(summary_z.to_string(index=False))


**Output**

.. code-block:: text

    Z-score: threshold=3.0
          Variable  Outlier (n)  Outlier (%)  Lower Bound  Upper Bound
      capital-loss         2216         4.54   -1121.5113    1296.5160
    hours-per-week          681         1.39       3.2481      77.5967
            fnlwgt          506         1.04 -127147.9417  506476.2109
      capital-gain          331         0.68  -21276.9895   23435.1248
     education-num          330         0.68       2.3652      17.7910
               age          186         0.38      -2.4879      79.7751


Example 4: Isolation Forest Outlier Detection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    print("Isolation Forest: contamination=0.05")
    summary_iso = detect_outliers(
        df,
        features=numeric_features,
        method="isoforest",
        contamination=0.05,
    )
    print(summary_iso.to_string(index=False))

**Output**

.. code-block:: text   

    Isolation Forest: contamination=0.05
         Variable  Outlier (n)  Outlier (%) Lower Bound Upper Bound
              age         2443          5.0         N/A         N/A
           fnlwgt         2443          5.0         N/A         N/A
    education-num         2443          5.0         N/A         N/A
     capital-gain         2443          5.0         N/A         N/A
     capital-loss         2443          5.0         N/A         N/A
   hours-per-week         2443          5.0         N/A         N/A


Example 5: Verbose ASCII Summary Report
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Setting ``verbose=True`` prints a formatted ASCII summary report directly
to the console, showing the detection method, total rows, and per-feature
outlier counts, percentages, and bounds. When no structured return flags
are set, the function returns ``None`` to suppress Jupyter auto-display —
the ASCII report is the sole output.

.. code-block:: python

   detect_outliers(
       df,
       features=numeric_features,
       method="iqr",
       threshold=1.5,
       verbose=True,
   )

**Output**

.. code-block:: text

                  OUTLIER DETECTION SUMMARY REPORT
   +------------------------+------------------------------------------+
   | Method                 | IQR (threshold=1.5)                      |
   | Total rows             | 48,842                                   |
   +------------------------+--------------+--------------+----------------+----------------+
   | Variable               |  Outlier (n) |  Outlier (%) |    Lower Bound |    Upper Bound |
   +------------------------+--------------+--------------+----------------+----------------+
   | hours-per-week         |       13,496 |        27.63 |        32.5000 |        52.5000 |
   | capital-gain           |        4,035 |         8.26 |         0.0000 |         0.0000 |
   | capital-loss           |        2,282 |         4.67 |         0.0000 |         0.0000 |
   | education-num          |        1,794 |         3.67 |         4.5000 |        16.5000 |
   | fnlwgt                 |        1,453 |         2.97 |   -62,586.7500 |   417,779.2500 |
   | age                    |          216 |         0.44 |        -2.0000 |        78.0000 |
   +------------------------+--------------+--------------+----------------+----------------+

   Total flagged rows (any feature): 20,284 (41.53%)


Example 6: Return Bounds for Downstream Use in ``data_doctor``
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Setting ``return_bounds=True`` returns a dictionary mapping each feature
to a ``(lower_bound, upper_bound)`` tuple alongside the summary DataFrame.
The bounds can be passed directly to :func:`data_doctor` as
``lower_cutoff`` and ``upper_cutoff``, creating a seamless workflow from
outlier detection to feature-level treatment.

.. code-block:: python

   summary_b, bounds = detect_outliers(
       df,
       features=numeric_features,
       method="iqr",
       return_bounds=True,
   )

   print("  Bounds per feature:")
   for feat, (lower, upper) in bounds.items():
       print(f"    {feat:<20} lower={lower:>10}  upper={upper:>10}")

   print("\n  Example: pass capital-gain bounds directly to data_doctor:")
   print(f"    lower_cutoff={bounds['capital-gain'][0]}")
   print(f"    upper_cutoff={bounds['capital-gain'][1]}")

**Output**

.. code-block:: text

   [12] return_bounds=True — bounds dict for downstream data_doctor use
     Bounds per feature:
       age                  lower=      -2.0  upper=      78.0
       fnlwgt               lower= -62586.75  upper= 417779.25
       education-num        lower=       4.5  upper=      16.5
       capital-gain         lower=       0.0  upper=       0.0
       capital-loss         lower=       0.0  upper=       0.0
       hours-per-week       lower=      32.5  upper=      52.5

     Example: pass capital-gain bounds directly to data_doctor:
       lower_cutoff=0.0
       upper_cutoff=0.0


DataFrame Analysis
-------------------

**Analyze DataFrame columns, including data type, null values, and unique value counts.**

The ``dataframe_profiler`` function provides a comprehensive summary of a DataFrame's columns, including information on data types, null values, unique values, and the most frequent values. It can output either a plain DataFrame for further processing or a styled DataFrame for visual presentation in Jupyter environments.

.. function:: dataframe_profiler(df, background_color=None, return_df=False, sort_cols_alpha=False)

    :param df: The DataFrame to analyze.
    :type df: pandas.DataFrame
    :param background_color: Hex color code or color name for background styling in the output 
                             DataFrame. Applies to specific columns, such as unique value totals 
                             and percentages. Defaults to ``None``.
    :type background_color: str, optional
    :param return_df: If ``True``, returns the plain DataFrame with summary statistics. If ``False``, 
                      returns a styled DataFrame for visual presentation. Defaults to ``False``.
    :type return_df: bool, optional
    :param sort_cols_alpha: If ``True``, sorts the DataFrame columns alphabetically in the output. 
                            Defaults to ``False``.
    :type sort_cols_alpha: bool, optional

    :returns: 
        - If ``return_df`` is ``True`` or running in a terminal environment, returns the plain 
          DataFrame containing column summary statistics.
        - If ``return_df`` is ``False`` and running in a Jupyter Notebook, returns a styled 
          DataFrame with optional background styling.
    :rtype: pandas.DataFrame
    :raises ValueError: If the DataFrame is empty or contains no columns.

.. admonition:: Notes

    - Automatically detects whether the function is running in a Jupyter Notebook or terminal and adjusts the output accordingly.
    - In Jupyter environments, uses Pandas' Styler for visual presentation. If the installed Pandas version does not support ``hide``, falls back to ``hide_index``.
    - Utilizes a ``tqdm`` progress bar to show the status of column processing.
    - Preprocesses columns to handle NaN values and replaces empty strings with Pandas' ``pd.NA`` for consistency.


.. rubric:: Implementation Examples
    :class: rubric-large

Census Income Example
^^^^^^^^^^^^^^^^^^^^^^

In the example below, we demonstrate how to use the ``dataframe_profiler`` 
function to analyze a DataFrame's columns. 

.. code-block:: python

    from eda_toolkit import dataframe_profiler

    dataframe_profiler(df=df)


**Output**

`Result on Census Income Data (Adapted from Kohavi, 1996, UCI Machine Learning Repository)` [1]_

.. code-block:: text

    Shape:  (48842, 15) 

    Processing columns: 100%|██████████| 15/15 [00:00<00:00, 74.38it/s]

    Total seconds of processing time: 0.351102

.. raw:: html

    <style type="text/css">
    .tg-wrap {
    width: 100%;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
    }
    .tg  {border:none;border-collapse:collapse;border-spacing:0;margin:0px auto;}
    .tg td{border-style:solid;border-width:0px;font-family:Consolas, monospace;font-size:11px;overflow:hidden;padding:0px 6px;
    word-break:normal;}
    .tg th{border-style:solid;border-width:0px;font-family:Consolas, monospace;font-size:11px;font-weight:normal;
    overflow:hidden;padding:0px 6px;word-break:normal;}
    .tg .tg-0pky{border-color:inherit;text-align:left;vertical-align:top}
    .tg .tg-dvpl{border-color:inherit;text-align:right;vertical-align:top}
    .tg .tg-rvpl{border-color:inherit;text-align:right;vertical-align:top}
    </style>
    <div class="tg-wrap">
    <table class="tg">
        <thead>
        <tr>
            <th class="tg-rvpl"></th>
            <th class="tg-rvpl"><span style="font-weight:bold">column</span></th>
            <th class="tg-rvpl"><span style="font-weight:bold">dtype</span></th>
            <th class="tg-0pky"><span style="font-weight:bold">null_total</span></th>
            <th class="tg-0pky"><span style="font-weight:bold">null_pct</span></th>
            <th class="tg-0pky"><span style="font-weight:bold">unique_values_total</span></th>
            <th class="tg-0pky"><span style="font-weight:bold">max_unique_value</span></th>
            <th class="tg-0pky"><span style="font-weight:bold">max_unique_value_total</span></th>
            <th class="tg-0pky"><span style="font-weight:bold">max_unique_value_pct</span></th>
        </tr>
        </thead>
        <tbody>
        <tr>
            <td class="tg-rvpl">0</td>
            <td class="tg-dvpl">age</td>
            <td class="tg-dvpl">int64</td>
            <td class="tg-dvpl">0</td>
            <td class="tg-dvpl">0.00</td>
            <td class="tg-dvpl">74</td>
            <td class="tg-dvpl">36</td>
            <td class="tg-dvpl">1348</td>
            <td class="tg-dvpl">2.76</td>
        </tr>
        <tr>
            <td class="tg-rvpl">1</td>
            <td class="tg-dvpl">workclass</td>
            <td class="tg-dvpl">object</td>
            <td class="tg-dvpl">963</td>
            <td class="tg-dvpl">1.97</td>
            <td class="tg-dvpl">9</td>
            <td class="tg-dvpl">Private</td>
            <td class="tg-dvpl">33906</td>
            <td class="tg-dvpl">69.42</td>
        </tr>
        <tr>
            <td class="tg-rvpl">2</td>
            <td class="tg-dvpl">fnlwgt</td>
            <td class="tg-dvpl">int64</td>
            <td class="tg-dvpl">0</td>
            <td class="tg-dvpl">0.00</td>
            <td class="tg-dvpl">28523</td>
            <td class="tg-dvpl">203488</td>
            <td class="tg-dvpl">21</td>
            <td class="tg-dvpl">0.04</td>
        </tr>
        <tr>
            <td class="tg-rvpl">3</td>
            <td class="tg-dvpl">education</td>
            <td class="tg-dvpl">object</td>
            <td class="tg-dvpl">0</td>
            <td class="tg-dvpl">0.00</td>
            <td class="tg-dvpl">16</td>
            <td class="tg-dvpl">HS-grad</td>
            <td class="tg-dvpl">15784</td>
            <td class="tg-dvpl">32.32</td>
        </tr>
        <tr>
            <td class="tg-rvpl">4</td>
            <td class="tg-dvpl">education-num</td>
            <td class="tg-dvpl">int64</td>
            <td class="tg-dvpl">0</td>
            <td class="tg-dvpl">0.00</td>
            <td class="tg-dvpl">16</td>
            <td class="tg-dvpl">9</td>
            <td class="tg-dvpl">15784</td>
            <td class="tg-dvpl">32.32</td>
        </tr>
        <tr>
            <td class="tg-rvpl">5</td>
            <td class="tg-dvpl">marital-status</td>
            <td class="tg-dvpl">object</td>
            <td class="tg-dvpl">0</td>
            <td class="tg-dvpl">0.00</td>
            <td class="tg-dvpl">7</td>
            <td class="tg-dvpl">Married-civ-spouse</td>
            <td class="tg-dvpl">22379</td>
            <td class="tg-dvpl">45.82</td>
        </tr>
        <tr>
            <td class="tg-rvpl">6</td>
            <td class="tg-dvpl">occupation</td>
            <td class="tg-dvpl">object</td>
            <td class="tg-dvpl">966</td>
            <td class="tg-dvpl">1.98</td>
            <td class="tg-dvpl">15</td>
            <td class="tg-dvpl">Prof-specialty</td>
            <td class="tg-dvpl">6172</td>
            <td class="tg-dvpl">12.64</td>
        </tr>
        <tr>
            <td class="tg-rvpl">7</td>
            <td class="tg-dvpl">relationship</td>
            <td class="tg-dvpl">object</td>
            <td class="tg-dvpl">0</td>
            <td class="tg-dvpl">0.00</td>
            <td class="tg-dvpl">6</td>
            <td class="tg-dvpl">Husband</td>
            <td class="tg-dvpl">19716</td>
            <td class="tg-dvpl">40.37</td>
        </tr>
        <tr>
            <td class="tg-rvpl">8</td>
            <td class="tg-dvpl">race</td>
            <td class="tg-dvpl">object</td>
            <td class="tg-dvpl">0</td>
            <td class="tg-dvpl">0.00</td>
            <td class="tg-dvpl">5</td>
            <td class="tg-dvpl">White</td>
            <td class="tg-dvpl">41762</td>
            <td class="tg-dvpl">85.50</td>
        </tr>
        <tr>
            <td class="tg-rvpl">9</td>
            <td class="tg-dvpl">sex</td>
            <td class="tg-dvpl">object</td>
            <td class="tg-dvpl">0</td>
            <td class="tg-dvpl">0.00</td>
            <td class="tg-dvpl">2</td>
            <td class="tg-dvpl">Male</td>
            <td class="tg-dvpl">32650</td>
            <td class="tg-dvpl">66.85</td>
        </tr>
        <tr>
            <td class="tg-rvpl">10</td>
            <td class="tg-dvpl">capital-gain</td>
            <td class="tg-dvpl">int64</td>
            <td class="tg-dvpl">0</td>
            <td class="tg-dvpl">0.00</td>
            <td class="tg-dvpl">123</td>
            <td class="tg-dvpl">0</td>
            <td class="tg-dvpl">44807</td>
            <td class="tg-dvpl">91.74</td>
        </tr>
        <tr>
            <td class="tg-rvpl">11</td>
            <td class="tg-dvpl">capital-loss</td>
            <td class="tg-dvpl">int64</td>
            <td class="tg-dvpl">0</td>
            <td class="tg-dvpl">0.00</td>
            <td class="tg-dvpl">99</td>
            <td class="tg-dvpl">0</td>
            <td class="tg-dvpl">46560</td>
            <td class="tg-dvpl">95.33</td>
        </tr>
        <tr>
            <td class="tg-rvpl">12</td>
            <td class="tg-dvpl">hours-per-week</td>
            <td class="tg-dvpl">int64</td>
            <td class="tg-dvpl">0</td>
            <td class="tg-dvpl">0.00</td>
            <td class="tg-dvpl">96</td>
            <td class="tg-dvpl">40</td>
            <td class="tg-dvpl">22803</td>
            <td class="tg-dvpl">46.69</td>
        </tr>
        <tr>
            <td class="tg-rvpl">13</td>
            <td class="tg-dvpl">native-country</td>
            <td class="tg-dvpl">object</td>
            <td class="tg-dvpl">274</td>
            <td class="tg-dvpl">0.56</td>
            <td class="tg-dvpl">42</td>
            <td class="tg-dvpl">United-States</td>
            <td class="tg-dvpl">43832</td>
            <td class="tg-dvpl">89.74</td>
        </tr>
        <tr>
            <td class="tg-rvpl">14</td>
            <td class="tg-dvpl">income</td>
            <td class="tg-dvpl">object</td>
            <td class="tg-dvpl">0</td>
            <td class="tg-dvpl">0.00</td>
            <td class="tg-dvpl">4</td>
            <td class="tg-dvpl">&lt;=50K</td>
            <td class="tg-dvpl">24720</td>
            <td class="tg-dvpl">50.61</td>
        </tr>
        </tbody>
    </table>
    </div>

\


DataFrame Column Names
^^^^^^^^^^^^^^^^^^^^^^^^^

``unique_values_total``
    This column indicates the total number of unique values present in each column of the DataFrame. It measures the distinct values that a column holds. For example, in the ``age`` column, there are 74 unique values, meaning the ages vary across 74 distinct entries.

``max_unique_value``
    This column shows the most frequently occurring value in each column. For example, in the ``workclass`` column, the most common value is ``Private``, indicating that this employment type is the most represented in the dataset. For numeric columns like ``capital-gain`` and ``capital-loss``, the most common value is ``0``, which suggests that the majority of individuals have no capital gain or loss.

``max_unique_value_total``
    This represents the count of the most frequently occurring value in each column. For instance, in the ``native-country`` column, the value ``United-States`` appears ``43,832`` times, indicating that the majority of individuals in the dataset are from the United States.

``max_unique_value_pct``
    This column shows the percentage that the most frequent value constitutes of the total number of rows. For example, in the ``race`` column, the value ``White`` makes up ``85.5%`` of the data, suggesting a significant majority of the dataset belongs to this racial group.

Calculation Details
^^^^^^^^^^^^^^^^^^^^^^^^^

- ``unique_values_total`` is calculated using the ``nunique()`` function, which counts the number of unique values in a column.
- ``max_unique_value`` is determined by finding the value with the highest frequency using ``value_counts()``. For string columns, any missing values (if present) are replaced with the string ``"null"`` before computing the frequency.
- ``max_unique_value_total`` is the frequency count of the ``max_unique_value``.
- ``max_unique_value_pct`` is the percentage of ``max_unique_value_total`` divided by the total number of rows in the DataFrame, providing an idea of how dominant the most frequent value is.

This analysis helps in identifying columns with a high proportion of dominant values, like ``<=50K`` in the ``income`` column, which appears ``24,720`` times, making up ``50.61%`` of the entries. This insight can be useful for understanding data distributions, identifying potential data imbalances, or even spotting opportunities for feature engineering in further data processing steps.

Generating Summary Tables for Variable Combinations
-----------------------------------------------------
**Generate and save summary tables for all possible combinations of specified variables in a DataFrame to an Excel file, complete with formatting and progress tracking.**

.. function:: summarize_all_combinations(df, variables, data_path, data_name, min_length=2)

    Generate summary tables for all possible combinations of the specified variables in the DataFrame and save them to an Excel file with a Table of Contents.

    :param df: The pandas DataFrame containing the data.
    :type df: pandas.DataFrame

    :param variables: List of column names from the DataFrame to generate combinations.
    :type variables: list of str

    :param data_path: Directory path where the output Excel file will be saved.
    :type data_path: str

    :param data_name: Name of the output Excel file.
    :type data_name: str

    :param min_length: Minimum size of the combinations to generate. Defaults to ``2``.
    :type min_length: int, optional

    :returns: A tuple containing:
              - A dictionary where keys are tuples of column names (combinations) and values are the corresponding summary DataFrames.
              - A list of all generated combinations, where each combination is represented as a tuple of column names.
    :rtype: tuple(dict, list)

.. admonition:: Notes

    - **Excel Output**:
        - Each combination is saved as a separate sheet in an Excel file.
        - A "Table of Contents" sheet is created with hyperlinks to each combination's summary table.
        - Sheet names are truncated to 31 characters to meet Excel's constraints.
    - **Formatting**:
        - Headers in all sheets are bold, left-aligned, and borderless.
        - Columns are auto-fitted to content length for improved readability.
        - A left-aligned format is applied to all columns in the output.
    - The function uses ``tqdm`` progress bars for tracking:
        - Combination generation.
        - Writing the Table of Contents.
        - Writing individual summary tables to Excel.

**The function returns two outputs**:

    1. ``summary_tables``: A dictionary where each key is a tuple representing a combination 
    of variables, and each value is a DataFrame containing the summary table for that combination. 
    Each summary table includes the count and proportion of occurrences for each unique combination of values.

    2. ``all_combinations``: A list of all generated combinations of the specified variables. 
    This is useful for understanding which combinations were analyzed and included in the summary tables.

**Implementation Example**

Below, we use the ``summarize_all_combinations`` function to generate summary tables for the specified 
variables from a DataFrame containing the census data [1]_.

.. note:: 

    Before proceeding with any further examples in this documentation, ensure that the ``age`` variable is binned into a new variable, ``age_group``.  
    Detailed instructions for this process can be found under :ref:`Binning Numerical Columns <Binning_Numerical_Columns>`.


.. code-block:: python

    from eda_toolkit import summarize_all_combinations

    # Define unique variables for the analysis
    unique_vars = [
        "age_group",
        "workclass",
        "education",
        "occupation",
        "race",
        "sex",
        "income",
    ]

    # Generate summary tables for all combinations of the specified variables
    summary_tables, all_combinations = summarize_all_combinations(
        df=df,
        data_path=data_output,
        variables=unique_vars,
        data_name="census_summary_tables.xlsx",
    )

    # Print all combinations of variables
    print(all_combinations)

**Output**

.. code-block:: text

    Generating combinations: 100%|██████████| 120/120 [00:01<00:00, 76.56it/s]
    Writing summary tables: 100%|██████████| 120/120 [00:41<00:00,  2.87it/s]
    Finalizing Excel file: 100%|██████████| 1/1 [00:00<00:00, 13706.88it/s]
    Data saved to ../data_output/census_summary_tables.xlsx

.. code-blocK:: text 

    [('age_group', 'workclass'),
    ('age_group', 'education'),
    ('age_group', 'occupation'),
    ('age_group', 'race'),
    ('age_group', 'sex'),
    ('age_group', 'income'),
    ('workclass', 'education'),
    ('workclass', 'occupation'),
    ('workclass', 'race'),
    ('workclass', 'sex'),
    ('workclass', 'income'),
    ('education', 'occupation'),
    ('education', 'race'),
    ('education', 'sex'),
    ('education', 'income'),
    ('occupation', 'race'),
    ('occupation', 'sex'),
    ('occupation', 'income'),
    ('race', 'sex'),
    ('race', 'income'),
    ('sex', 'income'),
    ('age_group', 'workclass', 'education'),
    ('age_group', 'workclass', 'occupation'),
    ('age_group', 'workclass', 'race'),
    ('age_group', 'workclass', 'sex'),
    ('age_group', 'workclass', 'income'),
    ('age_group', 'education', 'occupation'),
    ('age_group', 'education', 'race'),
    ('age_group', 'education', 'sex'),
    ('age_group', 'education', 'income'),
    ('age_group', 'occupation', 'race'),
    ('age_group', 'occupation', 'sex'),
    ('age_group', 'occupation', 'income'),
    ('age_group', 'race', 'sex'),
    ('age_group', 'race', 'income'),
    ('age_group', 'sex', 'income'),
    ('workclass', 'education', 'occupation'),
    ('workclass', 'education', 'race'),
    ('workclass', 'education', 'sex'),
    ('workclass', 'education', 'income'),
    ('workclass', 'occupation', 'race'),
    ('workclass', 'occupation', 'sex'),
    ('workclass', 'occupation', 'income'),
    ('workclass', 'race', 'sex'),
    ('workclass', 'race', 'income'),
    ('workclass', 'sex', 'income'),
    ('education', 'occupation', 'race'),
    ('education', 'occupation', 'sex'),
    ('education', 'occupation', 'income'),
    ('education', 'race', 'sex'),
    ('education', 'race', 'income'),
    ('education', 'sex', 'income'),
    ('occupation', 'race', 'sex'),
    ('occupation', 'race', 'income'),
    ('occupation', 'sex', 'income'),
    ('race', 'sex', 'income'),
    ('age_group', 'workclass', 'education', 'occupation'),
    ('age_group', 'workclass', 'education', 'race'),
    ('age_group', 'workclass', 'education', 'sex'),
    ('age_group', 'workclass', 'education', 'income'),
    ('age_group', 'workclass', 'occupation', 'race'),
    ('age_group', 'workclass', 'occupation', 'sex'),
    ('age_group', 'workclass', 'occupation', 'income'),
    ('age_group', 'workclass', 'race', 'sex'),
    ('age_group', 'workclass', 'race', 'income'),
    ('age_group', 'workclass', 'sex', 'income'),
    ('age_group', 'education', 'occupation', 'race'),
    ('age_group', 'education', 'occupation', 'sex'),
    ('age_group', 'education', 'occupation', 'income'),
    ('age_group', 'education', 'race', 'sex'),
    ('age_group', 'education', 'race', 'income'),
    ('age_group', 'education', 'sex', 'income'),
    ('age_group', 'occupation', 'race', 'sex'),
    ('age_group', 'occupation', 'race', 'income'),
    ('age_group', 'occupation', 'sex', 'income'),
    ('age_group', 'race', 'sex', 'income'),
    ('workclass', 'education', 'occupation', 'race'),
    ('workclass', 'education', 'occupation', 'sex'),
    ('workclass', 'education', 'occupation', 'income'),
    ('workclass', 'education', 'race', 'sex'),
    ('workclass', 'education', 'race', 'income'),
    ('workclass', 'education', 'sex', 'income'),
    ('workclass', 'occupation', 'race', 'sex'),
    ('workclass', 'occupation', 'race', 'income'),
    ('workclass', 'occupation', 'sex', 'income'),
    ('workclass', 'race', 'sex', 'income'),
    ('education', 'occupation', 'race', 'sex'),
    ('education', 'occupation', 'race', 'income'),
    ('education', 'occupation', 'sex', 'income'),
    ('education', 'race', 'sex', 'income'),
    ('occupation', 'race', 'sex', 'income'),
    ('age_group', 'workclass', 'education', 'occupation', 'race'),
    ('age_group', 'workclass', 'education', 'occupation', 'sex'),
    ('age_group', 'workclass', 'education', 'occupation', 'income'),
    ('age_group', 'workclass', 'education', 'race', 'sex'),
    ('age_group', 'workclass', 'education', 'race', 'income'),
    ('age_group', 'workclass', 'education', 'sex', 'income'),
    ('age_group', 'workclass', 'occupation', 'race', 'sex'),
    ('age_group', 'workclass', 'occupation', 'race', 'income'),
    ('age_group', 'workclass', 'occupation', 'sex', 'income'),
    ('age_group', 'workclass', 'race', 'sex', 'income'),
    ('age_group', 'education', 'occupation', 'race', 'sex'),
    ('age_group', 'education', 'occupation', 'race', 'income'),
    ('age_group', 'education', 'occupation', 'sex', 'income'),
    ('age_group', 'education', 'race', 'sex', 'income'),
    ('age_group', 'occupation', 'race', 'sex', 'income'),
    ('workclass', 'education', 'occupation', 'race', 'sex'),
    ('workclass', 'education', 'occupation', 'race', 'income'),
    ('workclass', 'education', 'occupation', 'sex', 'income'),
    ('workclass', 'education', 'race', 'sex', 'income'),
    ('workclass', 'occupation', 'race', 'sex', 'income'),
    ('education', 'occupation', 'race', 'sex', 'income'),
    ('age_group', 'workclass', 'education', 'occupation', 'race', 'sex'),
    ('age_group', 'workclass', 'education', 'occupation', 'race', 'income'),
    ('age_group', 'workclass', 'education', 'occupation', 'sex', 'income'),
    ('age_group', 'workclass', 'education', 'race', 'sex', 'income'),
    ('age_group', 'workclass', 'occupation', 'race', 'sex', 'income'),
    ('age_group', 'education', 'occupation', 'race', 'sex', 'income'),
    ('workclass', 'education', 'occupation', 'race', 'sex', 'income'),
    ('age_group',
    'workclass',
    'education',
    'occupation',
    'race',
    'sex',
    'income')]


When applied to the US Census data, the output Excel file will contain summary tables for all possible combinations of the specified variables. 
The first sheet will be a Table of Contents with hyperlinks to each summary table.

.. raw:: html

   <div class="no-click">

.. image:: ../assets/summarize_combos.gif
   :alt: EDA Toolkit Logo
   :align: left
   :width: 900px

.. raw:: html

   </div>

.. raw:: html
   
   <div style="height: 106px;"></div>



Saving DataFrames to Excel with Customized Formatting
-----------------------------------------------------
**Save multiple DataFrames to separate sheets in an Excel file with progress tracking and formatting.**

This section explains how to save multiple DataFrames to separate sheets in an 
Excel file with customized formatting using the ``save_dataframes_to_excel`` function.

.. function:: save_dataframes_to_excel(file_path, df_dict, decimal_places=0)

    Save DataFrames to an Excel file, applying formatting and autofitting columns.

    :param file_path: Full path to the output Excel file.
    :type file_path: str

    :param df_dict: Dictionary where keys are sheet names and values are DataFrames to save.
    :type df_dict: dict

    :param decimal_places: Number of decimal places to round numeric columns. Default is ``0``. When set to ``0``, numeric columns are saved as integers.
    :type decimal_places: int

.. admonition:: Notes

    - **Progress Tracking**: The function uses ``tqdm`` to display a progress bar while saving DataFrames to Excel sheets.
    - **Column Formatting**:
        - Columns are autofitted to content length and left-aligned by default.
        - Numeric columns are rounded to the specified decimal places and formatted accordingly.
        - Non-numeric columns are left-aligned.
    - **Header Styling**:
        - Headers are bold, left-aligned, and borderless.
    - **Dependencies**: This function requires the ``xlsxwriter`` library.

**The function performs the following tasks**:

- Writes each DataFrame to its respective sheet in the Excel file.
- Rounds numeric columns to the specified number of decimal places.
- Applies customized formatting to headers and cells.
- Autofits columns based on content length for improved readability.
- Tracks the saving process with a progress bar, making it user-friendly for large datasets.


**Implementation Example**

Below, we use the ``save_dataframes_to_excel`` function to save two DataFrames: 
the original DataFrame and a filtered DataFrame with ages between `18` and `40`.

.. code-block:: python

    from eda_toolkit import save_dataframes_to_excel

    file_name = "df_census.xlsx"  # Name of the output Excel file
    file_path = os.path.join(data_path, file_name) 

    # filter DataFrame to Ages 18-40
    filtered_df = df[(df["age"] > 18) & (df["age"] < 40)]

    df_dict = {
        "original_df": df,
        "ages_18_to_40": filtered_df,
    }

    save_dataframes_to_excel(
        file_path=file_path,
        df_dict=df_dict,
        decimal_places=0,
    )


**Output**

.. code-block:: text 

    Saving DataFrames: 100%|██████████| 2/2 [00:08<00:00,  4.34s/it]
    DataFrames saved to ../data/df_census.xlsx

The output Excel file will contain the original DataFrame and a filtered DataFrame as a separate tab with ages 
between `18` and `40`, each on separate sheets with customized formatting.


Creating Contingency Tables
----------------------------

**Create a contingency table from one or more columns in a DataFrame, with sorting options and an optional test of independence.**

This section explains how to create contingency tables from one or more columns
in a DataFrame with the ``contingency_table`` function, sort the results, and,
for two columns, test whether they are associated.

.. function:: contingency_table(df, cols=None, sort_by=0, test=False, missing_label="Missing", include_missing=False, verbose=True)

    :param df: The DataFrame to analyze.
    :type df: pandas.DataFrame
    :param cols: Name of the column (as a string) for a single column or list of column names for multiple columns. Must provide at least one column.
    :type cols: str or list of str, optional
    :param sort_by: Enter ``0`` to sort results by column groups (numbers in numeric order, missing values last); enter ``1`` to sort results by totals in descending order; enter ``2`` to sort by the absolute adjusted residual in descending order, so the combinations that depart most from independence come first (requires ``test=True``). Defaults to ``0``.
    :type sort_by: int, optional
    :param test: For exactly two columns, run a chi-square test of independence and return its results with the table. The table gains an ``'Expected'`` column (the count expected if the columns were independent) and an ``'Adj. Residual'`` column (the adjusted standardized residual; values beyond about ±2 mark combinations that occur more or less often than independence predicts). Combinations that never occur are included with a ``Total`` of 0. The test uses scipy's defaults, as ``generate_table1`` does: Yates' continuity correction is applied to a 2x2 table, and Cramer's V is computed from the uncorrected statistic. For a 2x2 table with an expected count below 5, the *p*-value comes from Fisher's exact test. Defaults to ``False``.
    :type test: bool, optional
    :param missing_label: Label shown for missing values in the grouping columns. Defaults to ``"Missing"``.
    :type missing_label: str, optional
    :param include_missing: Only used with ``test=True``. If ``False``, rows with a missing value in either column are left out of the table and the test, as in ``generate_table1``, and the number left out is reported. If ``True``, missing values are kept and tested as their own category. Defaults to ``False``.
    :type include_missing: bool, optional
    :param verbose: With ``test=True``, print a plain-language summary: the *p*-value and whether it is statistically significant at the 0.05 level, Cramer's V with a strength label (negligible, small, medium, or large, by Cohen's guidelines), the combination that departs most from independence, and any warning about small expected counts. Defaults to ``True``.
    :type verbose: bool, optional
    :raises ValueError: If no columns are specified, if ``sort_by`` is not ``0``, ``1``, or ``2``, if ``sort_by=2`` is used without ``test=True``, or if ``test=True`` is used with a number of columns other than two.
    :returns: A DataFrame containing the contingency table with the specified columns, a ``'Total'`` column representing the count of occurrences, and a ``'Percentage'`` column representing the percentage of the total count; the last row holds the overall totals. With ``test=True``, a tuple ``(table, results)``, where ``results`` is a dict with the keys ``"test"`` (``"chi-square"`` or ``"Fisher's exact"``), ``"statistic"``, ``"dof"``, ``"p_value"``, ``"cramers_v"``, ``"strength"``, ``"odds_ratio"`` (Fisher's exact only), ``"n"``, ``"n_missing_dropped"``, ``"yates_correction"``, ``"n_cells"``, ``"cells_expected_below_5"``, ``"min_expected"``, and ``"warning"``.
    :rtype: pandas.DataFrame or tuple(pandas.DataFrame, dict)

.. admonition:: Notes

    - With large samples, almost any association is statistically significant.
      Read Cramer's V and the residuals to judge how strong an association is,
      not only the *p*-value.
    - When many cells have an expected count below 5, the chi-square *p*-value
      may be unreliable, and the function warns. Combining rare categories
      usually helps.

**Implementation Example**

Below, we use the ``contingency_table`` function to create a contingency table 
from the specified columns in a DataFrame containing census data [1]_

.. code-block:: python

    from eda_toolkit import contingency_table

    contingency_table(
        df=df,
        cols=[
            "age_group",
            "workclass",
            "race",
            "sex",
        ],
        sort_by=1,
    )

.. note:: 

    You may notice a new variable, ``age_group``, is introduced. The logic for 
    generating this variable is :ref:`provided here <Binning_Numerical_Columns>`.


**Output**

The output will be a contingency table with the specified columns, showing the 
total counts and percentages of occurrences for each combination of values. The 
table will be sorted by the ``'Total'`` column in descending order because ``sort_by`` 
is set to ``1``.

.. code-block:: text

        age_group    workclass                race     sex  Total  Percentage
    0       30-39      Private               White    Male   5856       11.99
    1       18-29      Private               White    Male   5623       11.51
    2       40-49      Private               White    Male   4267        8.74
    3       18-29      Private               White  Female   3680        7.53
    4       50-59      Private               White    Male   2565        5.25
    ..        ...          ...                 ...     ...    ...         ...
    467     18-29  Without-pay               White  Female      1        0.00
    468     80-89      Private  Asian-Pac-Islander  Female      1        0.00
    469      < 18  Federal-gov  Amer-Indian-Eskimo  Female      1        0.00
    470     70-79    Local-gov               Black  Female      1        0.00
    471                                                     48842      100.00

    [472 rows x 6 columns]

**Testing Whether Two Columns Are Related**

With two columns and ``test=True``, ``contingency_table`` also runs a chi-square
test of independence. Below, we test whether ``workclass`` is related to ``sex``
in the census data [1]_, and sort the table so the combinations that depart most
from independence come first.

.. code-block:: python

    from eda_toolkit import contingency_table

    table, results = contingency_table(
        df=df,
        cols=["workclass", "sex"],
        test=True,
        sort_by=2,
    )
    table

**Output**

.. code-block:: text

    Test of independence: workclass vs sex
    --------------------------------------
    963 rows with a missing value were left out (include_missing=True keeps them as a category).
    Chi-square(8) = 1,069.64, n = 47,879
    p-value: < 0.001 (1.38e-225): statistically significant at the 0.05 level. An association this strong would be unlikely if the two columns were unrelated.
    Cramer's V: 0.149 (small association; 0 = none, 1 = perfect)
    Note: with large samples, even weak associations are statistically significant. Judge importance by Cramer's V and the residuals.
    Largest departure: workclass = Self-emp-not-inc, sex = Male (3,233 observed vs 2,590.7 expected, more than if unrelated; adjusted residual +22.94)

               workclass     sex  Total  Expected  Adj. Residual  Percentage
    0   Self-emp-not-inc  Female    629   1271.31         -22.94        1.31
    1   Self-emp-not-inc    Male   3233   2590.69          22.94        6.75
    2       Self-emp-inc    Male   1484   1137.03          18.26        3.10
    3       Self-emp-inc  Female    211    557.97         -18.26        0.44
    4                  ?  Female    839    604.38          11.88        1.75
    5                  ?    Male    997   1231.62         -11.88        2.08
    6            Private  Female  11599  11161.31           9.36       24.23
    7            Private    Male  22307  22744.69          -9.36       46.59
    8          Local-gov  Female   1258   1032.32           8.87        2.63
    9          Local-gov    Male   1878   2103.68          -8.87        3.92
    10         State-gov  Female    763    652.11           5.41        1.59
    11         State-gov    Male   1218   1328.89          -5.41        2.54
    12       Federal-gov    Male    980    960.61           1.11        2.05
    13       Federal-gov  Female    452    471.39          -1.11        0.94
    14      Never-worked  Female      3      3.29          -0.20        0.01
    15      Never-worked    Male      7      6.71           0.20        0.01
    16       Without-pay  Female      7      6.91           0.04        0.01
    17       Without-pay    Male     14     14.09          -0.04        0.03
    18                            47879  47879.00            NaN      100.00

The 963 rows with a missing ``workclass`` are left out of the test. The ``?``
category is a separate code that the census data itself uses for an unknown work
class, so it is kept as a category. The association is statistically
significant, but Cramer's V of 0.149 marks it as small. The residuals show where
it comes from: men are over-represented among the self-employed, and women in
private-sector, local government, and state government jobs, and in the ``?``
category.

\

Generating Summaries (Table 1)
----------------------------------------

Create a summary statistics table for both categorical and continuous variables 
in a DataFrame. This section describes how to generate a summary "Table 1" from 
a given dataset using the ``generate_table1`` function. It supports automatic detection 
of variable types, pretty-printing, optional export to Markdown, and *p*-value adjustments.

.. function:: generate_table1(df, apply_bonferroni=False, apply_bh_fdr=False, categorical_cols=None, continuous_cols=None, decimal_places=2, export_markdown=False, drop_columns=None, drop_variables=None, markdown_path=None, max_categories=None, detect_binary_numeric=True, return_markdown_only=False, value_counts=False, include_types="both", combine=True, groupby_col=None, use_fisher_exact=False, use_welch=True, proportion_relative_to_cohort=True, include_overall=True)

   :param df: Input DataFrame containing the data to summarize.
   :type df: pandas.DataFrame

   :param apply_bonferroni: Whether to apply Bonferroni correction to *p*-values.
   :type apply_bonferroni: bool, optional

   :param apply_bh_fdr: Whether to apply Benjamini-Hochberg FDR correction to *p*-values.
   :type apply_bh_fdr: bool, optional

   :param categorical_cols: List of categorical column names. If None, inferred automatically.
   :type categorical_cols: list of str, optional

   :param continuous_cols: List of continuous column names. If None, inferred automatically.
   :type continuous_cols: list of str, optional

   :param decimal_places: Number of decimal places for rounding statistics.
   :type decimal_places: int, optional

   :param export_markdown: Whether to export the table(s) to Markdown files.
   :type export_markdown: bool, optional

   :param drop_columns: Column name or list of column names to drop from the final output.
   :type drop_columns: str or list of str, optional

   :param drop_variables: Variable name or list of variables to exclude from output.
   :type drop_variables: str or list of str, optional

   :param markdown_path: Output path or filename prefix for Markdown export.
   :type markdown_path: str or Path, optional

   :param max_categories: Maximum number of category levels to display in value counts.
   :type max_categories: int, optional

   :param detect_binary_numeric: Whether to reclassify numeric variables with ≤2 unique values as categorical.
   :type detect_binary_numeric: bool, optional

   :param return_markdown_only: If ``True``, returns Markdown string(s) instead of DataFrame(s).
   :type return_markdown_only: bool, optional

   :param value_counts: If ``True``, include value counts and proportions for categorical variables.
   :type value_counts: bool, optional

   :param include_types: Which types of variables to include: ``"categorical"``, ``"continuous"``, or ``"both"``.
   :type include_types: str

   :param combine: If ``True``, return a single DataFrame when ``include_types`` is ``"both"``; otherwise, return tuple.
   :type combine: bool, optional

   :param groupby_col: Optional column name for binary group comparisons (e.g., treatment vs. control).
   :type groupby_col: str, optional

   :param use_fisher_exact: Whether to use Fisher's Exact Test for 2x2 categorical comparisons.
   :type use_fisher_exact: bool, optional

   :param use_welch: Whether to use Welch's t-test (default). If ``False``, uses Student's t-test.
   :type use_welch: bool, optional

   :param proportion_relative_to_cohort: If ``True``, categorical value
      count proportions are calculated relative to the total cohort size.
      If ``False``, proportions are calculated relative to the number of
      non-missing values for that variable. Default is ``True``.
   :type proportion_relative_to_cohort: bool, optional

   :param include_overall: If ``True``, inserts an "Overall" column
      containing ``mean (SD)`` for continuous variables and ``n (%)``
      for categorical variables. Default is ``True``.
   :type include_overall: bool, optional

   :returns:
      - If ``include_types="both"`` and ``combine=False``: tuple of two DataFrames (continuous, categorical)
      - If ``include_types="both"`` and ``combine=True``: single combined DataFrame
      - If ``include_types="continuous"`` or ``"categorical"``: single DataFrame
      - If ``export_markdown=True`` and ``return_markdown_only=True``: returns Markdown string or dict of strings
      - Grouped continuous variables display ``mean (SD)`` per group (e.g. ``3.45 (1.23)``)
      - Grouped categorical variables display ``n (%)`` per group

   :rtype: pandas.DataFrame or tuple or str or dict

.. note::

   - Bonferroni and Benjamini-Hochberg FDR corrections are mutually exclusive;
     passing both raises a ``ValueError``.
   - When ``apply_bh_fdr=True``, the BH correction is applied globally across
     all p-values (both continuous and categorical) simultaneously.
   - When ``groupby_col`` is set and a categorical variable produces a crosstab
     with fewer or more than two group columns, that variable is skipped with a
     ``UserWarning`` rather than silently dropped.
   - ``drop_columns`` and ``drop_variables`` are applied to the returned
     DataFrames unconditionally, regardless of whether ``export_markdown``
     is set.
   - Value counts rows are only generated when ``include_types`` is
     ``"categorical"`` or ``"both"``, never when ``"continuous"``.
   - When ``proportion_relative_to_cohort=False``, value count percentages
     reflect the share of non-missing observations rather than the full
     cohort, which can be useful when missingness varies across variables.
   - The "Overall" column added by ``include_overall`` is inserted as the
     second column (immediately after "Variable") in both continuous and
     categorical output DataFrames.

.. important::

    By default, ``combine=True``, so the function returns a single DataFrame containing  
    both continuous and categorical summaries. This may introduce visual clutter,  
    as categorical rows do not use columns like mean, standard deviation, median, min, or max.  
    These columns are automatically removed when generating a categorical-only summary.  

    To separate the summaries for clarity or further processing, set ``combine=False``  
    and unpack the result into two distinct objects:

    .. code-block:: python

        df_cont, df_cat = generate_table1(df, combine=False)

    This provides greater flexibility for formatting, exporting, or downstream analysis.

.. important::

   When using ``combine=False``, the function returns a **tuple of two** ``TableWrapper`` objects: one for continuous variables and one for categorical variables.

   The ``TableWrapper`` class is a lightweight wrapper designed to override the string representation of a DataFrame, enabling pretty-print formatting (e.g., tables) when the result is printed in a Jupyter cell. The wrapper preserves full access to the underlying DataFrame through attribute forwarding.

   .. code-block:: python

      class TableWrapper:
          """
          Wraps a DataFrame to override its string output without affecting
          Jupyter display.
          """
          def __init__(self, df, string):
              self._df = df
              self._string = string

          def __str__(self):
              return self._string

          def __getattr__(self, attr):
              return getattr(self._df, attr)

          def __getitem__(self, key):
              return self._df[key]

          def __len__(self):
              return len(self._df)

          def __iter__(self):
              return iter(self._df)

   Because ``TableWrapper`` overrides ``__str__`` but not ``__repr__``, assigning the result of ``generate_table1()`` to a single variable like this::

       table1 = generate_table1(df, combine=False)

   will show a tuple of object addresses instead of nicely formatted tables::

       (<eda_toolkit.data_manager.TableWrapper at 0x...>, <eda_toolkit.data_manager.TableWrapper at 0x...>)

   To avoid this, you have **two preferred options**:

   1. **Assign the output to two separate variables**::

          table1_cont, table1_cat = generate_table1(df, combine=False)

      Then display them individually::

          table1_cont
          table1_cat

   2. **Don't assign the result at all** when calling from a notebook or REPL cell; this will trigger automatic pretty-printing of both tables, with a blank line in between::

          generate_table1(df, combine=False)

   This design keeps the output clean for interactive use while still supporting unpacking in scripts and pipelines.

.. rubric:: Implementation Examples
    :class: rubric-large


Example 1: Mixed Summary Table ``(value_counts=False)``
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In the example below, we generate a summary table from a dataset containing both 
categorical and continuous variables. We explicitly define which columns fall into 
each category,although the ``generate_table1`` function also supports automatic 
detection of variable types if desired.

The summary output is automatically pretty-printed in the console using the 
``table1_to_str`` utility. This formatting is applied behind the scenes whenever 
a summary table is printed, making it especially helpful for reading outputs 
within notebooks or logging environments.

In this case, we specify ``export_markdown=True`` and provide a filename via
``markdown_path``. This allows the summary to be exported in Markdown format
for use in reports, documentation, or publishing platforms like Jupyter Book or Quarto.
When ``include_types="both"`` and ``combine=True`` (the default), both continuous and 
categorical summaries are merged into a single DataFrame and written to two separate 
Markdown files with ``_continuous.md`` and ``_categorical.md`` suffixes.

We also set ``value_counts=False`` to limit each categorical variable to a single 
summary row, rather than expanding into one row per category-level value.

.. code-block:: python

    from eda_toolkit import generate_table1

    table1 = generate_table1(
        df=df,
        categorical_cols=["sex", "race", "workclass"],
        continuous_cols=["hours-per-week", "age", "education-num"],
        value_counts=False,
        max_categories=3,
        export_markdown=True,
        decimal_places=0,
        markdown_path="table1_summary.md",
    )

    print(table1)


**Output** 

.. code-block:: text

    Variable       | Overall       | Type        | Mean | SD | Median | Min | Max | Mode    | Missing (n) | Missing (%) | Count  | Proportion (%) 
   ----------------|---------------|-------------|------|----|--------|-----|-----|---------|-------------|-------------|--------|----------------
    hours-per-week | 40 (12)       | Continuous  | 40   | 12 | 40     | 1   | 99  | 40      | 0           | 0           | 48,842 | 100            
    age            | 39 (14)       | Continuous  | 39   | 14 | 37     | 17  | 90  | 36      | 0           | 0           | 48,842 | 100            
    education-num  | 10 (3)        | Continuous  | 10   | 3  | 10     | 1   | 16  | 9       | 0           | 0           | 48,842 | 100            
    sex            | 48,842 (100%) | Categorical |      |    |        |     |     | Male    | 0           | 0           | 48,842 | 100            
    race           | 48,842 (100%) | Categorical |      |    |        |     |     | White   | 0           | 0           | 48,842 | 100            
    workclass      | 47,879 (98%)  | Categorical |      |    |        |     |     | Private | 963         | 2           | 47,879 | 98    


.. note::

    If ``categorical_cols`` or ``continuous_cols`` are not specified, ``generate_table1``  
    will automatically detect them based on the column data types. Additionally, numeric  
    columns with two or fewer unique values can be reclassified as categorical using  
    the ``detect_binary_numeric=True`` setting (enabled by default).  
    
    When ``value_counts=True``, one row will be generated for each category-value pair  
    rather than for the variable as a whole.


Example 2: Mixed Summary Table ``(value_counts=True)``
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In this example, we call ``generate_table1`` without manually specifying which 
columns are categorical or continuous. Instead, the function automatically detects 
variable types based on data types. Numeric columns with two or fewer unique values 
are also reclassified as categorical by default 
(controlled via ``detect_binary_numeric=True``).

We set ``value_counts=True`` to generate a separate summary row for each unique value 
within a categorical variable, rather than a single row per variable. To keep 
the output concise, we limit each breakdown to the top 3 most frequent values 
using ``max_categories=3``.

We also enable ``export_markdown=True`` to export the summaries in Markdown format. 
While you can specify a custom markdown_path, if none is provided, the output files 
are saved to the current working directory.

Since ``include_types="both"`` is the default and ``combine=True`` by default as well, 
the underlying summaries are merged into a single DataFrame for display, but two 
separate Markdown files are still generated with suffixes that reflect the type of 
summary:

- ``table1_summary_continuous.md``
- ``table1_summary_categorical.md``

This setup is ideal for detailed reporting, especially when working with 
downstream tools like Jupyter Book, Quarto, or static site generators.


.. code-block:: python

    from eda_toolkit import generate_table1

    table1_cont, table1_cat = generate_table1(
        df=df,
        value_counts=True,
        max_categories=3,
        combine=False,
        export_markdown=True,
        markdown_path="table1_summary.md",
    )

    table1_cont = table1_cont.drop(columns=["Type", "Mode"])
    table1_cat = table1_cat.drop(columns=["Type"])

**Output**


``table1_cont``

.. raw:: html

    <style type="text/css">
    .tg  {border-collapse:collapse;border-spacing:0;margin:0px auto;}
    .tg td{border-color:black;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;
    overflow:hidden;padding:0px 0px;word-break:normal;}
    .tg th{border-color:black;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;
    font-weight:normal;overflow:hidden;padding:0px 0px;word-break:normal;}
    .tg .tg-2b7s{text-align:right;vertical-align:bottom}
    .tg .tg-6ic8{border-color:inherit;font-weight:bold;text-align:right;vertical-align:top}
    .tg .tg-l2oz{font-weight:bold;text-align:right;vertical-align:top}
    .tg .tg-amwm{font-weight:bold;text-align:center;vertical-align:top}
    .tg .tg-jkyp{border-color:inherit;text-align:right;vertical-align:bottom}
    .tg .tg-8d8j{text-align:center;vertical-align:bottom}
    @media screen and (max-width: 767px) {.tg {width: auto !important;}.tg col {width: auto !important;}.tg-wrap {overflow-x: auto;-webkit-overflow-scrolling: touch;margin: auto 0px;}}</style>
    <div class="tg-wrap"><table class="tg" style="undefined;table-layout: fixed; width: 623px"><colgroup>
    <col style="width: 95px">
    <col style="width: 150px">
    <col style="width: 73px">
    <col style="width: 65px">
    <col style="width: 85px">
    <col style="width: 55px">
    <col style="width: 53px">
    <col style="width: 46px">
    <col style="width: 73px">
    </colgroup>
    <thead>
    <tr>
        <th class="tg-6ic8">Variable</th>
        <th class="tg-amwm">Overall</th>
        <th class="tg-l2oz">Median</th>
        <th class="tg-l2oz">Min</th>
        <th class="tg-l2oz">Max</th>
        <th class="tg-amwm">Missing (n)</th>
        <th class="tg-amwm">Missing (%)</th>
        <th class="tg-amwm">Count</th>
        <th class="tg-amwm">Proportion (%)</th>
    </tr></thead>
    <tbody>
    <tr>
        <td class="tg-jkyp">age</td>
        <td class="tg-8d8j">38.64 (13.71)</td>
        <td class="tg-2b7s">37</td>
        <td class="tg-2b7s">17</td>
        <td class="tg-2b7s">90</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">48,842</td>
        <td class="tg-8d8j">100</td>
    </tr>
    <tr>
        <td class="tg-jkyp">capital-gain</td>
        <td class="tg-8d8j">1,079.07 (7,452.02)</td>
        <td class="tg-2b7s">0</td>
        <td class="tg-2b7s">0.00</td>
        <td class="tg-2b7s">99,999.00</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">48,842</td>
        <td class="tg-8d8j">100</td>
    </tr>
    <tr>
        <td class="tg-2b7s">capital-loss</td>
        <td class="tg-8d8j">87.50 (403.00)</td>
        <td class="tg-2b7s">0</td>
        <td class="tg-2b7s">0.00</td>
        <td class="tg-2b7s">4,356.00</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">48,842</td>
        <td class="tg-8d8j">100</td>
    </tr>
    <tr>
        <td class="tg-2b7s">education-num</td>
        <td class="tg-8d8j">10.08 (2.57)</td>
        <td class="tg-2b7s">10</td>
        <td class="tg-2b7s">1</td>
        <td class="tg-2b7s">16</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">48,842</td>
        <td class="tg-8d8j">100</td>
    </tr>
    <tr>
        <td class="tg-2b7s">fnlwgt</td>
        <td class="tg-8d8j">189,664.13 (105,604.03)</td>
        <td class="tg-2b7s">178,144.50</td>
        <td class="tg-2b7s">12,285.00</td>
        <td class="tg-2b7s">1,490,400.00</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">48,842</td>
        <td class="tg-8d8j">100</td>
    </tr>
    <tr>
        <td class="tg-2b7s">hours-per-week</td>
        <td class="tg-8d8j">40.42 (12.39)</td>
        <td class="tg-2b7s">40</td>
        <td class="tg-2b7s">1</td>
        <td class="tg-2b7s">99</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">48,842</td>
        <td class="tg-8d8j">100</td>
    </tr>
    </tbody></table></div>

.. raw:: html
   
   <div style="height: 50px;"></div>
   
``table1_cat``

.. raw:: html

    <style type="text/css">
    .tg  {border-collapse:collapse;border-spacing:0;margin:0px auto;}
    .tg td{border-color:black;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;
    overflow:hidden;padding:0px 0px;word-break:normal;}
    .tg th{border-color:black;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;
    font-weight:normal;overflow:hidden;padding:0px 0px;word-break:normal;}
    .tg .tg-2b7s{text-align:right;vertical-align:bottom}
    .tg .tg-l2oz{font-weight:bold;text-align:right;vertical-align:top}
    .tg .tg-amwm{font-weight:bold;text-align:center;vertical-align:top}
    .tg .tg-8d8j{text-align:center;vertical-align:bottom}
    @media screen and (max-width: 767px) {.tg {width: auto !important;}.tg col {width: auto !important;}.tg-wrap {overflow-x: auto;-webkit-overflow-scrolling: touch;margin: auto 0px;}}</style>
    <div class="tg-wrap"><table class="tg" style="margin-left: 11px;undefined;table-layout: fixed; width: 663px"><colgroup>
    <col style="width: 240px">
    <col style="width: 110px">
    <col style="width: 120px">
    <col style="width: 50px">
    <col style="width: 50px">
    <col style="width: 44px">
    <col style="width: 70px">
    </colgroup>
    <thead>
    <tr>
        <th class="tg-l2oz">Variable</th>
        <th class="tg-l2oz">Overall</th>
        <th class="tg-l2oz">Mode</th>
        <th class="tg-amwm">Missing (n)</th>
        <th class="tg-amwm">Missing (%)</th>
        <th class="tg-amwm">Count</th>
        <th class="tg-amwm">Proportion (%)</th>
    </tr></thead>
    <tbody>
    <tr>
        <td class="tg-2b7s">workclass</td>
        <td class="tg-2b7s">47,879 (98.03%)</td>
        <td class="tg-2b7s">Private</td>
        <td class="tg-8d8j">963</td>
        <td class="tg-8d8j">1.97</td>
        <td class="tg-8d8j">47,879</td>
        <td class="tg-8d8j">98.03</td>
    </tr>
    <tr>
        <td class="tg-2b7s">workclass = Private</td>
        <td class="tg-2b7s">33,906 (69.42%)</td>
        <td class="tg-2b7s">Private</td>
        <td class="tg-8d8j">963</td>
        <td class="tg-8d8j">1.97</td>
        <td class="tg-8d8j">33,906</td>
        <td class="tg-8d8j">69.42</td>
    </tr>
    <tr>
        <td class="tg-2b7s">workclass = Self-emp-not-inc</td>
        <td class="tg-2b7s">3,862 (7.91%)</td>
        <td class="tg-2b7s">Private</td>
        <td class="tg-8d8j">963</td>
        <td class="tg-8d8j">1.97</td>
        <td class="tg-8d8j">3,862</td>
        <td class="tg-8d8j">7.91</td>
    </tr>
    <tr>
        <td class="tg-2b7s">workclass = Local-gov</td>
        <td class="tg-2b7s">3,136 (6.42%)</td>
        <td class="tg-2b7s">Private</td>
        <td class="tg-8d8j">963</td>
        <td class="tg-8d8j">1.97</td>
        <td class="tg-8d8j">3,136</td>
        <td class="tg-8d8j">6.42</td>
    </tr>
    <tr>
        <td class="tg-2b7s">education</td>
        <td class="tg-2b7s">48,842 (100.00%)</td>
        <td class="tg-2b7s">HS-grad</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">48,842</td>
        <td class="tg-8d8j">100.00</td>
    </tr>
    <tr>
        <td class="tg-2b7s">education = HS-grad</td>
        <td class="tg-2b7s">15,784 (32.32%)</td>
        <td class="tg-2b7s">HS-grad</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">15,784</td>
        <td class="tg-8d8j">32.32</td>
    </tr>
    <tr>
        <td class="tg-2b7s">education = Some-college</td>
        <td class="tg-2b7s">10,878 (22.27%)</td>
        <td class="tg-2b7s">HS-grad</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">10,878</td>
        <td class="tg-8d8j">22.27</td>
    </tr>
    <tr>
        <td class="tg-2b7s">education = Bachelors</td>
        <td class="tg-2b7s">8,025 (16.43%)</td>
        <td class="tg-2b7s">HS-grad</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">8,025</td>
        <td class="tg-8d8j">16.43</td>
    </tr>
    <tr>
        <td class="tg-2b7s">marital-status</td>
        <td class="tg-2b7s">48,842 (100.00%)</td>
        <td class="tg-2b7s">Married-civ-spouse</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">48,842</td>
        <td class="tg-8d8j">100.00</td>
    </tr>
    <tr>
        <td class="tg-2b7s">marital-status =&nbsp;&nbsp;&nbsp;Married-civ-spouse</td>
        <td class="tg-2b7s">22,379 (45.82%)</td>
        <td class="tg-2b7s">Married-civ-spouse</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">22,379</td>
        <td class="tg-8d8j">45.82</td>
    </tr>
    <tr>
        <td class="tg-2b7s">marital-status = Never-married</td>
        <td class="tg-2b7s">16,117 (33.00%)</td>
        <td class="tg-2b7s">Married-civ-spouse</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">16,117</td>
        <td class="tg-8d8j">33</td>
    </tr>
    <tr>
        <td class="tg-2b7s">marital-status = Divorced</td>
        <td class="tg-2b7s">6,633 (13.58%)</td>
        <td class="tg-2b7s">Married-civ-spouse</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">6,633</td>
        <td class="tg-8d8j">13.58</td>
    </tr>
    <tr>
        <td class="tg-2b7s">occupation</td>
        <td class="tg-2b7s">47,876 (98.02%)</td>
        <td class="tg-2b7s">Prof-specialty</td>
        <td class="tg-8d8j">966</td>
        <td class="tg-8d8j">1.98</td>
        <td class="tg-8d8j">47,876</td>
        <td class="tg-8d8j">98.02</td>
    </tr>
    <tr>
        <td class="tg-2b7s">occupation = Prof-specialty</td>
        <td class="tg-2b7s">6,172 (12.64%)</td>
        <td class="tg-2b7s">Prof-specialty</td>
        <td class="tg-8d8j">966</td>
        <td class="tg-8d8j">1.98</td>
        <td class="tg-8d8j">6,172</td>
        <td class="tg-8d8j">12.64</td>
    </tr>
    <tr>
        <td class="tg-2b7s">occupation = Craft-repair</td>
        <td class="tg-2b7s">6,112 (12.51%)</td>
        <td class="tg-2b7s">Prof-specialty</td>
        <td class="tg-8d8j">966</td>
        <td class="tg-8d8j">1.98</td>
        <td class="tg-8d8j">6,112</td>
        <td class="tg-8d8j">12.51</td>
    </tr>
    <tr>
        <td class="tg-2b7s">occupation = Exec-managerial</td>
        <td class="tg-2b7s">6,086 (12.46%)</td>
        <td class="tg-2b7s">Prof-specialty</td>
        <td class="tg-8d8j">966</td>
        <td class="tg-8d8j">1.98</td>
        <td class="tg-8d8j">6,086</td>
        <td class="tg-8d8j">12.46</td>
    </tr>
    <tr>
        <td class="tg-2b7s">relationship</td>
        <td class="tg-2b7s">48,842 (100.00%)</td>
        <td class="tg-2b7s">Husband</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">48,842</td>
        <td class="tg-8d8j">100.00</td>
    </tr>
    <tr>
        <td class="tg-2b7s">relationship = Husband</td>
        <td class="tg-2b7s">19,716 (40.37%)</td>
        <td class="tg-2b7s">Husband</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">19,716</td>
        <td class="tg-8d8j">40.37</td>
    </tr>
    <tr>
        <td class="tg-2b7s">relationship = Not-in-family</td>
        <td class="tg-2b7s">12,583 (25.76%)</td>
        <td class="tg-2b7s">Husband</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">12,583</td>
        <td class="tg-8d8j">25.76</td>
    </tr>
    <tr>
        <td class="tg-2b7s">relationship = Own-child</td>
        <td class="tg-2b7s">7,581 (15.52%)</td>
        <td class="tg-2b7s">Husband</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">7,581</td>
        <td class="tg-8d8j">15.52</td>
    </tr>
    <tr>
        <td class="tg-2b7s">race</td>
        <td class="tg-2b7s">48,842 (100.00%)</td>
        <td class="tg-2b7s">White</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">48,842</td>
        <td class="tg-8d8j">100.00</td>
    </tr>
    <tr>
        <td class="tg-2b7s">race = White</td>
        <td class="tg-2b7s">41,762 (85.50%)</td>
        <td class="tg-2b7s">White</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">41,762</td>
        <td class="tg-8d8j">85.5</td>
    </tr>
    <tr>
        <td class="tg-2b7s">race = Black</td>
        <td class="tg-2b7s">4,685 (9.59%)</td>
        <td class="tg-2b7s">White</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">4,685</td>
        <td class="tg-8d8j">9.59</td>
    </tr>
    <tr>
        <td class="tg-2b7s">race = Asian-Pac-Islander</td>
        <td class="tg-2b7s">1,519 (3.11%)</td>
        <td class="tg-2b7s">White</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">1,519</td>
        <td class="tg-8d8j">3.11</td>
    </tr>
    <tr>
        <td class="tg-2b7s">sex</td>
        <td class="tg-2b7s">48,842 (100.00%)</td>
        <td class="tg-2b7s">Male</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">48,842</td>
        <td class="tg-8d8j">100.00</td>
    </tr>
    <tr>
        <td class="tg-2b7s">sex = Male</td>
        <td class="tg-2b7s">32,650 (66.85%)</td>
        <td class="tg-2b7s">Male</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">32,650</td>
        <td class="tg-8d8j">66.85</td>
    </tr>
    <tr>
        <td class="tg-2b7s">sex = Female</td>
        <td class="tg-2b7s">16,192 (33.15%)</td>
        <td class="tg-2b7s">Male</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">16,192</td>
        <td class="tg-8d8j">33.15</td>
    </tr>
    <tr>
        <td class="tg-2b7s">native-country</td>
        <td class="tg-2b7s">48,568 (99.44%)</td>
        <td class="tg-2b7s">United-States</td>
        <td class="tg-8d8j">274</td>
        <td class="tg-8d8j">0.56</td>
        <td class="tg-8d8j">48,568</td>
        <td class="tg-8d8j">99.44</td>
    </tr>
    <tr>
        <td class="tg-2b7s">native-country = United-States</td>
        <td class="tg-2b7s">43,832 (89.74%)</td>
        <td class="tg-2b7s">United-States</td>
        <td class="tg-8d8j">274</td>
        <td class="tg-8d8j">0.56</td>
        <td class="tg-8d8j">43,832</td>
        <td class="tg-8d8j">89.74</td>
    </tr>
    <tr>
        <td class="tg-2b7s">native-country = Mexico</td>
        <td class="tg-2b7s">951 (1.95%)</td>
        <td class="tg-2b7s">United-States</td>
        <td class="tg-8d8j">274</td>
        <td class="tg-8d8j">0.56</td>
        <td class="tg-8d8j">951</td>
        <td class="tg-8d8j">1.95</td>
    </tr>
    <tr>
        <td class="tg-2b7s">native-country = ?</td>
        <td class="tg-2b7s">583 (1.19%)</td>
        <td class="tg-2b7s">United-States</td>
        <td class="tg-8d8j">274</td>
        <td class="tg-8d8j">0.56</td>
        <td class="tg-8d8j">583</td>
        <td class="tg-8d8j">1.19</td>
    </tr>
    <tr>
        <td class="tg-2b7s">income</td>
        <td class="tg-2b7s">48,842 (100.00%)</td>
        <td class="tg-2b7s">&lt;=50K</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">48,842</td>
        <td class="tg-8d8j">100.00</td>
    </tr>
    <tr>
        <td class="tg-2b7s">income = &lt;=50K</td>
        <td class="tg-2b7s">24,720 (50.61%)</td>
        <td class="tg-2b7s">&lt;=50K</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">24,720</td>
        <td class="tg-8d8j">50.61</td>
    </tr>
    <tr>
        <td class="tg-2b7s">income = &lt;=50K.</td>
        <td class="tg-2b7s">12,435 (25.46%)</td>
        <td class="tg-2b7s">&lt;=50K</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">12,435</td>
        <td class="tg-8d8j">25.46</td>
    </tr>
    <tr>
        <td class="tg-2b7s">income = &gt;50K</td>
        <td class="tg-2b7s">7,841 (16.05%)</td>
        <td class="tg-2b7s">&lt;=50K</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">0</td>
        <td class="tg-8d8j">7,841</td>
        <td class="tg-8d8j">16.05</td>
    </tr>
    </tbody></table></div>

.. raw:: html
   
   <div style="height: 50px;"></div>

Example 3: Group Comparisons (*P*-Values)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In this example we first turn the continuous `fnlwgt` variable into two new categorical factors:

1. **Equal-width bins** (``fnlwgt_bin``), so each interval spans the same numeric range.  
2. **Quantile bins** (``fnlwgt_bin_quantile``), so each bin holds roughly the same number of observations.


After creating those, we build a mixed summary table that computes *p*-values for the two income groups (``<=50K`` vs. ``>50K``), alongside other categorical variables.

.. code-block:: python

    import pandas as pd

    # Equal-width bins
    df["fnlwgt_bin"] = pd.cut(
        df["fnlwgt"],
        bins=5,
        labels=[f"Bin {i}" for i in range(1, 6)],
        include_lowest=True,
    )
    # Select our new bins plus other categorical fields
    df_table1_cat = df[["fnlwgt_bin", "age_group", "income"]]


.. code-block:: python

    from eda_toolkit import generate_table1

    # Generate Table 1 comparing income groups
    p_value_table_1_cat = generate_table1(
        df=df_table1_cat,
        value_counts=True,
        include_types="categorical",
        export_markdown=True,
        groupby_col="income",
        drop_columns=[
            "Missing (n)",
            "Missing (%)",
            "income",   # drop the raw income column itself
            "Type",     # drop internal type metadata
            "Mode",     # drop mode metadata
        ],
        drop_variables="income",
    )

    print(p_value_table_1_cat)

.. code-block:: text

    Using Chi-squared test for variable: fnlwgt_bin_width
    Using Chi-squared test for variable: age_group
    Using Chi-squared test for variable: sex
    Using Chi-squared test for variable: marital-status
    Using Chi-squared test for variable: income


**Output**

.. raw:: html

    <style type="text/css">
    .tg  {border-collapse:collapse;border-spacing:0;margin:0px auto;}
    .tg td{border-color:black;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;
    overflow:hidden;padding:0px 0px;word-break:normal;}
    .tg th{border-color:black;border-style:solid;border-width:1px;font-family:Arial, sans-serif;font-size:14px;
    font-weight:normal;overflow:hidden;padding:0px 0px;word-break:normal;}
    .tg .tg-2b7s{text-align:right;vertical-align:bottom}
    .tg .tg-l2oz{font-weight:bold;text-align:right;vertical-align:top}
    .tg .tg-amwm{font-weight:bold;text-align:right;vertical-align:top}
    .tg .tg-8d8j{text-align:right;vertical-align:bottom}
    @media screen and (max-width: 767px) {.tg {width: auto !important;}.tg col {width: auto !important;}.tg-wrap {overflow-x: auto;-webkit-overflow-scrolling: touch;margin: auto 0px;}}
    </style>
    <div class="tg-wrap">
      <table class="tg" style="table-layout: fixed; width: 600px">
        <colgroup>
          <col style="width: 160px">
          <col style="width: 115px">
          <col style="width: 100px">
          <col style="width: 125px">
          <col style="width: 125px">
          <col style="width: 60px">
        </colgroup>
        <thead>
          <tr>
            <th class="tg-l2oz">Variable</th>
            <th class="tg-l2oz">Overall</th>
            <th class="tg-amwm">Proportion (%)</th>
            <th class="tg-amwm">&le;50K (n = 37,155)</th>
            <th class="tg-amwm">&gt;50K (n = 11,687)</th>
            <th class="tg-amwm">P-value</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td class="tg-2b7s">fnlwgt_bin_width</td>
            <td class="tg-2b7s">48,842 (100.00%)</td>
            <td class="tg-8d8j">100.00</td>
            <td class="tg-8d8j">37,155 (76.07%)</td>
            <td class="tg-8d8j">11,687 (23.93%)</td>
            <td class="tg-8d8j">0.66</td>
          </tr>
          <tr>
            <td class="tg-2b7s">fnlwgt_bin_width = Bin 1</td>
            <td class="tg-2b7s">42,729 (87.48%)</td>
            <td class="tg-8d8j">87.48</td>
            <td class="tg-8d8j">32,517 (87.52%)</td>
            <td class="tg-8d8j">10,212 (87.38%)</td>
            <td class="tg-8d8j"></td>
          </tr>
          <tr>
            <td class="tg-2b7s">fnlwgt_bin_width = Bin 2</td>
            <td class="tg-2b7s">5,898 (12.08%)</td>
            <td class="tg-8d8j">12.08</td>
            <td class="tg-8d8j">4,466 (12.02%)</td>
            <td class="tg-8d8j">1,432 (12.25%)</td>
            <td class="tg-8d8j"></td>
          </tr>
          <tr>
            <td class="tg-2b7s">fnlwgt_bin_width = Bin 3</td>
            <td class="tg-2b7s">186 (0.38%)</td>
            <td class="tg-8d8j">0.38</td>
            <td class="tg-8d8j">148 (0.40%)</td>
            <td class="tg-8d8j">38 (0.33%)</td>
            <td class="tg-8d8j"></td>
          </tr>
          <tr>
            <td class="tg-2b7s">fnlwgt_bin_width = Bin 4</td>
            <td class="tg-2b7s">22 (0.05%)</td>
            <td class="tg-8d8j">0.05</td>
            <td class="tg-8d8j">18 (0.05%)</td>
            <td class="tg-8d8j">4 (0.03%)</td>
            <td class="tg-8d8j"></td>
          </tr>
          <tr>
            <td class="tg-2b7s">fnlwgt_bin_width = Bin 5</td>
            <td class="tg-2b7s">7 (0.01%)</td>
            <td class="tg-8d8j">0.01</td>
            <td class="tg-8d8j">6 (0.02%)</td>
            <td class="tg-8d8j">1 (0.01%)</td>
            <td class="tg-8d8j"></td>
          </tr>
          <tr>
            <td class="tg-2b7s">age_group</td>
            <td class="tg-2b7s">48,842 (100.00%)</td>
            <td class="tg-8d8j">100.00</td>
            <td class="tg-8d8j">37,155 (76.07%)</td>
            <td class="tg-8d8j">11,687 (23.93%)</td>
            <td class="tg-8d8j">0.00</td>
          </tr>
          <tr>
            <td class="tg-2b7s">age_group = 18&ndash;29</td>
            <td class="tg-2b7s">13,920 (28.50%)</td>
            <td class="tg-8d8j">28.50</td>
            <td class="tg-8d8j">13,174 (35.46%)</td>
            <td class="tg-8d8j">746 (6.38%)</td>
            <td class="tg-8d8j"></td>
          </tr>
          <tr>
            <td class="tg-2b7s">age_group = 30&ndash;39</td>
            <td class="tg-2b7s">12,929 (26.47%)</td>
            <td class="tg-8d8j">26.47</td>
            <td class="tg-8d8j">9,468 (25.48%)</td>
            <td class="tg-8d8j">3,461 (29.61%)</td>
            <td class="tg-8d8j"></td>
          </tr>
          <tr>
            <td class="tg-2b7s">age_group = 40&ndash;49</td>
            <td class="tg-2b7s">10,724 (21.96%)</td>
            <td class="tg-8d8j">21.96</td>
            <td class="tg-8d8j">6,738 (18.13%)</td>
            <td class="tg-8d8j">3,986 (34.11%)</td>
            <td class="tg-8d8j"></td>
          </tr>
          <tr>
            <td class="tg-2b7s">age_group = 50&ndash;59</td>
            <td class="tg-2b7s">6,619 (13.55%)</td>
            <td class="tg-8d8j">13.55</td>
            <td class="tg-8d8j">4,110 (11.06%)</td>
            <td class="tg-8d8j">2,509 (21.47%)</td>
            <td class="tg-8d8j"></td>
          </tr>
          <tr>
            <td class="tg-2b7s">age_group = 60&ndash;69</td>
            <td class="tg-2b7s">3,054 (6.25%)</td>
            <td class="tg-8d8j">6.25</td>
            <td class="tg-8d8j">2,245 (6.04%)</td>
            <td class="tg-8d8j">809 (6.92%)</td>
            <td class="tg-8d8j"></td>
          </tr>
          <tr>
            <td class="tg-2b7s">age_group = 70&ndash;79</td>
            <td class="tg-2b7s">815 (1.67%)</td>
            <td class="tg-8d8j">1.67</td>
            <td class="tg-8d8j">668 (1.80%)</td>
            <td class="tg-8d8j">147 (1.26%)</td>
            <td class="tg-8d8j"></td>
          </tr>
          <tr>
            <td class="tg-2b7s">age_group = &lt; 18</td>
            <td class="tg-2b7s">595 (1.22%)</td>
            <td class="tg-8d8j">1.22</td>
            <td class="tg-8d8j">595 (1.60%)</td>
            <td class="tg-8d8j">0 (0.00%)</td>
            <td class="tg-8d8j"></td>
          </tr>
          <tr>
            <td class="tg-2b7s">age_group = 80&ndash;89</td>
            <td class="tg-2b7s">131 (0.27%)</td>
            <td class="tg-8d8j">0.27</td>
            <td class="tg-8d8j">115 (0.31%)</td>
            <td class="tg-8d8j">16 (0.14%)</td>
            <td class="tg-8d8j"></td>
          </tr>
          <tr>
            <td class="tg-2b7s">age_group = 90&ndash;99</td>
            <td class="tg-2b7s">55 (0.11%)</td>
            <td class="tg-8d8j">0.11</td>
            <td class="tg-8d8j">42 (0.11%)</td>
            <td class="tg-8d8j">13 (0.11%)</td>
            <td class="tg-8d8j"></td>
          </tr>
          <tr>
            <td class="tg-2b7s">age_group = 100 +</td>
            <td class="tg-2b7s">0 (0.00%)</td>
            <td class="tg-8d8j">0.00</td>
            <td class="tg-8d8j">0 (0.00%)</td>
            <td class="tg-8d8j">0 (0.00%)</td>
            <td class="tg-8d8j"></td>
          </tr>
        </tbody>
      </table>
    </div>


.. raw:: html
   
   <div style="height: 50px;"></div>


.. note::

    - ``groupby_col="income"`` enables group comparison across the two income categories.
    - ``age_group`` and ``fnlwgt_bin_width`` are summarized as categorical variables with frequency counts and group-wise breakdowns.
    - ``value_counts=True`` includes one row per unique value in each categorical variable.
    - ``drop_columns`` and ``drop_variables`` help simplify the final output for presentation by removing metadata and redundant columns.
    - ``export_markdown=True`` writes the summary table to a Markdown file for convenient reporting and sharing.


This example illustrates how the same function can be used to perform basic univariate statistical testing across groups while producing a ready-to-export Markdown summary.

.. raw:: html
   
   <div style="height: 50px;"></div>


Highlighting Specific Columns in a DataFrame
---------------------------------------------

This section explains how to highlight specific columns in a DataFrame using the ``highlight_columns`` function.

**Highlight specific columns in a DataFrame with a specified background color.**

.. function:: highlight_columns(df, columns, color="yellow")

    :param df: The DataFrame to be styled.
    :type df: pandas.DataFrame
    :param columns: List of column names to be highlighted.
    :type columns: list of str
    :param color: The background color to be applied for highlighting (default is ``"yellow"``).
    :type color: str, optional

    :returns: A Styler object with the specified columns highlighted.
    :rtype: pandas.io.formats.style.Styler

**Implementation Example**

Below, we use the ``highlight_columns`` function to highlight the ``age`` and ``education`` 
columns in the first 5 rows of the census [1]_ DataFrame with a pink background color.

.. code-block:: python

    from eda_toolkit import highlight_columns

    highlighted_df = highlight_columns(
        df=df.head(),
        columns=["age", "education"],
        color="#F8C5C8",
    )

    highlighted_df

**Output**

The output will be a DataFrame with the specified columns highlighted in the given background color. 
The ``age`` and ``education`` columns will be highlighted in pink.

The resulting styled DataFrame can be displayed in a Jupyter Notebook or saved to an 
HTML file using the ``.render()`` method of the Styler object.


.. raw:: html

    <style type="text/css">
    .tg  {border:none;border-collapse:collapse;border-spacing:0;margin:0px auto;}
    .tg td{border-style:solid;border-width:0px;font-family:monospace, sans-serif;font-size:11px;overflow:hidden;padding:0px 5px;
    word-break:normal;}
    .tg th{border-style:solid;border-width:0px;font-family:monospace, sans-serif;font-size:11px;font-weight:normal;
    overflow:hidden;padding:0px 5px;word-break:normal;}
    .tg .tg-zv36{background-color:#ffffff;border-color:inherit;font-weight:bold;text-align:left;vertical-align:top}
    .tg .tg-c6of{background-color:#ffffff;border-color:inherit;text-align:left;vertical-align:top}
    .tg .tg-7g6k{background-color:#ffffff;border-color:inherit;font-weight:bold;text-align:center;vertical-align:top}
    .tg .tg-3xi5{background-color:#ffffff;border-color:inherit;text-align:center;vertical-align:top}
    .tg .tg-6qlg{background-color:#FFCCCC;border-color:inherit;text-align:center;vertical-align:top}
    @media screen and (max-width: 767px) {.tg {width: auto !important;}.tg col {width: auto !important;}.tg-wrap {overflow-x: auto;-webkit-overflow-scrolling: touch;margin: auto 0px;}}</style>
    <div class="tg-wrap"><table class="tg"><thead>
    <tr>
        <th class="tg-c6of"></th>
        <th class="tg-7g6k">age</th>
        <th class="tg-7g6k">workclass</th>
        <th class="tg-7g6k">fnlwgt</th>
        <th class="tg-7g6k">education</th>
        <th class="tg-7g6k">education-num</th>
        <th class="tg-7g6k">marital-status</th>
        <th class="tg-7g6k">occupation</th>
        <th class="tg-7g6k">relationship</th>
    </tr></thead>
    <tbody>
    <tr>
        <td class="tg-zv36">census_id</td>
        <td class="tg-3xi5"></td>
        <td class="tg-3xi5"></td>
        <td class="tg-3xi5"></td>
        <td class="tg-3xi5"></td>
        <td class="tg-3xi5"></td>
        <td class="tg-3xi5"></td>
        <td class="tg-3xi5"></td>
        <td class="tg-3xi5"></td>
    </tr>
    <tr>
        <td class="tg-c6of">582248222</td>
        <td class="tg-6qlg">39</td>
        <td class="tg-3xi5">State-gov</td>
        <td class="tg-3xi5">77516</td>
        <td class="tg-6qlg">Bachelors</td>
        <td class="tg-3xi5">13</td>
        <td class="tg-3xi5">Never-married</td>
        <td class="tg-3xi5">Adm-clerical</td>
        <td class="tg-3xi5">Not-in-family</td>
    </tr>
    <tr>
        <td class="tg-c6of">561810758</td>
        <td class="tg-6qlg">50</td>
        <td class="tg-3xi5">Self-emp-not-inc</td>
        <td class="tg-3xi5">83311</td>
        <td class="tg-6qlg">Bachelors</td>
        <td class="tg-3xi5">13</td>
        <td class="tg-3xi5">Married-civ-spouse</td>
        <td class="tg-3xi5">Exec-managerial</td>
        <td class="tg-3xi5">Husband</td>
    </tr>
    <tr>
        <td class="tg-c6of">598098459</td>
        <td class="tg-6qlg">38</td>
        <td class="tg-3xi5">Private</td>
        <td class="tg-3xi5">215646</td>
        <td class="tg-6qlg">HS-grad</td>
        <td class="tg-3xi5">9</td>
        <td class="tg-3xi5">Divorced</td>
        <td class="tg-3xi5">Handlers-cleaners</td>
        <td class="tg-3xi5">Not-in-family</td>
    </tr>
    <tr>
        <td class="tg-c6of">776705221</td>
        <td class="tg-6qlg">53</td>
        <td class="tg-3xi5">Private</td>
        <td class="tg-3xi5">234721</td>
        <td class="tg-6qlg">11th</td>
        <td class="tg-3xi5">7</td>
        <td class="tg-3xi5">Married-civ-spouse</td>
        <td class="tg-3xi5">Handlers-cleaners</td>
        <td class="tg-3xi5">Husband</td>
    </tr>
    <tr>
        <td class="tg-c6of">479262902</td>
        <td class="tg-6qlg">28</td>
        <td class="tg-3xi5">Private</td>
        <td class="tg-3xi5">338409</td>
        <td class="tg-6qlg">Bachelors</td>
        <td class="tg-3xi5">13</td>
        <td class="tg-3xi5">Married-civ-spouse</td>
        <td class="tg-3xi5">Prof-specialty</td>
        <td class="tg-3xi5">Wife</td>
    </tr>
    </tbody></table></div>

\

.. _Binning_Numerical_Columns:

Binning Numerical Columns
---------------------------

Binning numerical columns is a technique used to convert continuous numerical 
data into discrete categories or "bins." This is especially useful for simplifying 
analysis, creating categorical features from numerical data, or visualizing the 
distribution of data within specific ranges. The process of binning involves 
dividing a continuous range of values into a series of intervals, or "bins," and 
then assigning each value to one of these intervals.

.. note::

    The code snippets below create age bins and assign a corresponding age group 
    label to each age in the DataFrame. The ``pd.cut`` function from pandas is used to 
    categorize the ages and assign them to a new column, ``age_group``. Adjust the bins 
    and labels as needed for your specific data.


Below, we use the ``age`` column of the census data [1]_ from the UCI Machine Learning Repository as an example:

1. **Bins Definition**:
   The bins are defined by specifying the boundaries of each interval. For example, 
   in the code snippet below, the ``bin_ages`` list specifies the boundaries for age groups:

   .. code-block:: python

        bin_ages = [
            0,
            18,
            30,
            40,
            50,
            60,
            70,
            80,
            90,
            100,
            float("inf"),
        ]


   Each pair of consecutive elements in ``bin_ages`` defines a bin. For example:
   
   - The first bin is ``[0, 18)``,
   - The second bin is ``[18, 30)``,
   - and so on.  

\

2. **Labels for Bins**:
   The ``label_ages`` list provides labels corresponding to each bin:

   .. code-block:: python

        label_ages = [
            "< 18",
            "18-29",
            "30-39",
            "40-49",
            "50-59",
            "60-69",
            "70-79",
            "80-89",
            "90-99",
            "100 +",
        ]

   These labels are used to categorize the numerical values into meaningful groups.

3. **Applying the Binning**:
   The `pd.cut <https://pandas.pydata.org/docs/reference/api/pandas.cut.html>`_ function 
   from Pandas is used to apply the binning process. For each value in the ``age`` 
   column of the DataFrame, it assigns a corresponding label based on which bin the 
   value falls into. Here, ``right=False`` indicates that each bin includes the 
   left endpoint but excludes the right endpoint. For example, if ``bin_ages = 
   [0, 10, 20, 30]``, then a value of ``10`` will fall into the bin ``[10, 20)`` and 
   be labeled accordingly.

   .. code-block:: python

       df["age_group"] = pd.cut(
           df["age"],
           bins=bin_ages,
           labels=label_ages,
           right=False,
       )

   **Mathematically**, for a given value `x` in the ``age`` column:

   .. math::

       \text{age\_group} = 
       \begin{cases} 
        < 18 & \text{if } 0 \leq x < 18 \\
        18-29 & \text{if } 18 \leq x < 30 \\
        \vdots \\
        100 + & \text{if } x \geq 100 
       \end{cases}

   The parameter ``right=False`` in ``pd.cut`` means that the bins are left-inclusive 
   and right-exclusive, except for the last bin, which is always right-inclusive 
   when the upper bound is infinity (``float("inf")``).

Group-by Imputer
-------------------

**Impute missing values using group-level statistics with optional fallback logic.**

The ``groupby_imputer`` function provides a simple, transparent, and statistically
grounded approach for imputing missing values in a DataFrame using **group-specific
summary statistics**. Instead of applying a single global imputation value, this
function computes statistics within meaningful subgroups, preserving structure
and heterogeneity in the data.

This approach is especially useful when missingness depends on categorical
attributes such as demographic groups, job categories, or experimental conditions.

**Key Features**

- **Group-aware imputation** using one or more categorical variables
- Supports common summary statistics: mean, median, min, max
- **Fallback logic** for sparse or empty groups
- Option to **preserve the original column** or overwrite in place
- Fully vectorized and interpretable, no black-box modeling

.. function:: groupby_imputer(df, impute_col, by, stat="mean", fallback="global", as_new_col=True, new_col_name=None)

    :param df: Input DataFrame containing missing values to impute.
    :type df: pandas.DataFrame

    :param impute_col: Name of the column containing missing values.
    :type impute_col: str

    :param by: One or more categorical columns used to define groups.
        Group-level statistics are computed within each unique combination
        of these columns.
    :type by: str or list of str

    :param stat: Summary statistic used for imputation.
        Supported values are ``"mean"``, ``"median"``, ``"min"``, and ``"max"``.
    :type stat: str, optional

    :param fallback: Value used when a group contains no non-null observations
        for ``impute_col``.
        - ``"global"`` uses the overall statistic computed across the entire column
        - A numeric value (int or float) uses a fixed fallback
    :type fallback: str or int or float, optional

    :param as_new_col: If ``True``, a new imputed column is created and the original
        column is left unchanged. If ``False``, imputation is performed in place.
    :type as_new_col: bool, optional

    :param new_col_name: Optional custom name for the imputed column.
        Ignored if ``as_new_col=False``.
    :type new_col_name: str, optional

    :returns: A DataFrame with missing values imputed according to group-level
        statistics and fallback logic.
    :rtype: pandas.DataFrame

    :raises ValueError:
        - If ``stat`` is not one of ``"mean"``, ``"median"``, ``"min"``, or ``"max"``.

.. admonition:: Notes

    - Group statistics are computed using non-null values only.
    - If a group contains only missing values, the fallback value is applied.
    - Using ``as_new_col=True`` is recommended for exploratory workflows to
      preserve the original data for comparison.
    - This method is deterministic and fully interpretable, making it suitable
      for regulated or audited modeling environments.

\

.. rubric:: Group-wise Imputation Examples
    :class: rubric-large

In the example below, missing values are introduced artificially into the
``"age"`` column of the Adult Income dataset. The goal is to impute these missing
values using **group-level means**, defined by combinations of ``"workclass"``
and ``"education"``.

Two fallback strategies are demonstrated:

1. **Global fallback**, where groups with insufficient data fall back to the
   overall mean
2. **Fixed-value fallback**, where a constant value is used instead

.. code-block:: python

    from eda_toolkit import groupby_imputer
    import numpy as np

    # Introduce missingness for demonstration
    df.loc[
        df.sample(frac=0.3, random_state=42).index, "age"
    ] = np.nan

    # 1. Group-wise mean imputation with global fallback
    X_global = groupby_imputer(
        df=df,
        impute_col="age",
        by=["workclass", "education"],
        stat="mean",
        fallback="global",
        as_new_col=True,
    )

    print("\n### Head with global fallback ###")
    print(X_global[["age", "age_mean_imputed"]].head())

    print("Means:")
    print(f"Original df['age'].mean(): {df['age'].mean()}")
    print(f"Imputed (global fallback) mean: {X_global['age_mean_imputed'].mean()}")


**Output**

.. code-block:: text

    ### Head with global fallback ###
                age  age_mean_imputed
    census_id                        
    582248222   NaN         38.495238
    561810758   NaN         45.110837
    598098459  38.0         38.000000
    776705221  53.0         53.000000
    479262902   NaN         37.249330
    Means:
    Original df['age'].mean(): 38.597911608997045
    Imputed (global fallback) mean: 38.621605730469135

.. code-block:: python

    from eda_toolkit import groupby_imputer
    import numpy as np

    # Introduce missingness for demonstration
    df.loc[
        df.sample(frac=0.3, random_state=42).index, "age"
    ] = np.nan

    # 2. Group-wise mean imputation with fixed fallback
    X_fixed = groupby_imputer(
        df=df,
        impute_col="age",
        by=["workclass", "education"],
        stat="mean",
        fallback=50,
        as_new_col=True,
    )

    print("\n### Head with fixed fallback=50 ###")
    print(X_fixed[["age", "age_mean_imputed"]].head())
    print("Means:")
    print(f"Original df['age'].mean(): {df['age'].mean()}")
    print(f"Imputed (fixed fallback=50) mean: {X_fixed['age_mean_imputed'].mean()}")

    print("\n### Comparison summary ###")
    print(f"Missingness in original age: {df['age'].isna().mean()}")
    print(f"Global fallback mean: {X_global['age_mean_imputed'].mean()}")
    print(f"Fixed fallback=50 mean: {X_fixed['age_mean_imputed'].mean()}")

**Output**

.. code-block:: text

    ### Head with fixed fallback=50 ###
        age  age_mean_imputed
    0   NaN         38.495238
    1   NaN         45.110837
    2  38.0         38.000000
    3  53.0         53.000000
    4   NaN         37.249330

    Means:
    Original df['age'].mean(): 38.597911608997045
    Imputed (fixed fallback=50) mean: 38.6904730183637

    ### Comparison summary ###
    Missingness in original age: 0.30000818967282256
    Global fallback mean: 38.621605730469135
    Fixed fallback=50 mean: 38.6904730183637


**Interpretation**

- Group-level imputation preserves differences across workclass and education
  categories that would be lost under global imputation.
- The global fallback maintains consistency with the original distribution.
- Fixed fallback values may be useful for domain-driven constraints but can
  introduce bias if not chosen carefully.

Group-aware imputation provides a strong baseline that often outperforms naive
global strategies while remaining transparent and easy to audit.


Delete Inactive DataFrames
-----------------------------

**Safely clean up unused pandas DataFrames from a namespace to reduce memory usage**

The ``del_inactive_dataframes`` utility is designed to help manage memory in
interactive environments such as Jupyter notebooks, scripts, and cloud runtimes
(including Google Colab). It inspects a namespace (by default, the notebook or
script that calls it), identifies pandas DataFrames, and optionally deletes those
that are no longer needed.

Unlike manual ``del`` calls, this function provides **visibility, safety, and
auditability**:

- Preview what would be deleted before committing
- Preserve explicitly named DataFrames
- Confirm whether each deleted DataFrame was actually freed, and report what
  still holds the ones that were not
- Handle notebook output caches that can silently retain memory
- Optionally track memory usage before and after cleanup
- Produce readable summaries using Rich tables when available

This makes it particularly useful during exploratory analysis, large ETL
pipelines, and long-running notebooks.

**Key Capabilities**

- **Selective deletion** based on an explicit keep list
- **Dry-run mode** to preview deletions without modifying state
- **Freed-memory check**: follows the arrays that hold each DataFrame's data, so
  a Series or view that still shares the data is reported instead of "freed"
- Optional release of notebook output caches (``Out``, ``_``, ``_14``) and
  Google Colab's copy of the last displayed DataFrame
- Optional **garbage collection** after deletion
- Optional **memory tracking** at the DataFrame and process level
- **Creation times** for each DataFrame with ``track_dataframes()``
- Optional **column type suggestions** that estimate memory savings
- Works with the caller's globals by default, or any user-managed namespace
  dictionary

.. function:: del_inactive_dataframes(dfs_to_keep, del_dataframes=False, namespace=None, include_ipython_cache=False, dry_run=False, run_gc=True, track_memory=False, memory_mode="dataframes", suggest_dtypes=False, sort_by="created", guess_created=True, verbose=True)

    :param dfs_to_keep: Name or names of DataFrame variables to preserve.
        All other DataFrames may be deleted when ``del_dataframes=True``.
    :type dfs_to_keep: str or iterable of str

    :param del_dataframes: Whether to actually delete inactive DataFrames.
        If ``False``, the function only reports what would be deleted.
    :type del_dataframes: bool, optional

    :param namespace: Namespace dictionary to inspect and optionally modify.
        If ``None``, the function uses the globals of the code that called it
        (your notebook or script), so ``namespace=globals()`` is optional. Pass
        a custom dict when you manage DataFrames in a container.
    :type namespace: dict, optional

    :param include_ipython_cache: Whether to treat notebook output-cache
        references to DataFrames (``_``, ``__``, ``___``, ``_<number>``, and the
        matching ``Out`` entries) as deletable, so the memory they hold can be
        released. In Google Colab, this also releases the copy Colab keeps of
        the last displayed DataFrame for its interactive table button. Has no
        effect in plain Python. If ``False``, a DataFrame kept alive only by
        these caches is reported as still referenced.
    :type include_ipython_cache: bool, optional

    :param dry_run: If ``True``, show planned deletions without deleting
        anything. Works with or without ``del_dataframes=True``.
    :type dry_run: bool, optional

    :param run_gc: Whether to call ``gc.collect()`` after deletions occur.
    :type run_gc: bool, optional

    :param track_memory: Whether to report each DataFrame's size and memory
        before and after cleanup. Each object is counted once, even if several
        names refer to it.
    :type track_memory: bool, optional

    :param memory_mode: Controls which memory metrics are reported:

        - ``"dataframes"`` reports total pandas DataFrame memory
        - ``"all"`` also reports process RSS and the system's available RAM
          (requires ``psutil``)
    :type memory_mode: str, optional

    :param suggest_dtypes: If ``True``, estimate the memory saved by cheaper
        column types in the DataFrames that remain. Nothing is converted.
        Text columns with at most 50% unique values are suggested as
        ``category``, integers as the smallest signed integer type that holds
        their range, whole-number floats with no missing values as integers,
        and other ``float64`` columns as ``float32`` (marked lossy).
    :type suggest_dtypes: bool, optional

    :param sort_by: Order of the active DataFrames table: ``"created"`` (oldest
        first), ``"size"`` (largest first, needs ``track_memory=True``), or
        ``"name"``. The returned ``"active"`` list is always alphabetical.
    :type sort_by: str, optional

    :param guess_created: For DataFrames that ``track_dataframes()`` did not
        record, guess the creation cell from the notebook's input history (the
        most recent cell that assigns the name). Guesses are shown as
        ``cell N (guess)``. Set to ``False`` to show ``unknown`` instead.
    :type guess_created: bool, optional

    :param verbose: Whether to print formatted output. If ``False``, the function
        returns results silently.
    :type verbose: bool, optional

    :returns: Summary dictionary with the keys ``"active"``, ``"to_delete"``,
        ``"deleted"``, ``"freed"`` (deleted names whose DataFrame was released),
        ``"still_referenced"`` (deleted name to what still holds it),
        ``"remaining"``, ``"sizes_mb"``, ``"created"``, ``"dtype_savings"``,
        ``"dtype_suggestions"`` (lossless suggestions only, as
        ``{dataframe: {column: dtype}}``), ``"colab_released"``,
        ``"used_rich"``, and ``"memory"``.
    :rtype: dict

    :raises ValueError:
        - If ``memory_mode`` is not one of ``"dataframes"`` or ``"all"``.
        - If ``sort_by`` is not one of ``"created"``, ``"size"``, or ``"name"``.

.. function:: track_dataframes(enable=True)

    Record when each DataFrame is created in a notebook session (Jupyter,
    JupyterLab, VS Code, or Google Colab). Call it once near the top of a
    notebook. After every cell, each new DataFrame is stamped with the time and
    the cell number that created it, and ``del_inactive_dataframes`` shows them
    in its ``Created`` column. DataFrames that already exist when tracking starts
    are not stamped.

    :param enable: ``True`` to start tracking, ``False`` to stop.
    :type enable: bool, optional

    :returns: ``True`` if tracking is active. In a plain Python script, tracking
        is not available; the function warns and returns ``False``.
    :rtype: bool

.. admonition:: Notes

    - A namespace is simply a dictionary mapping variable names to objects.
    - Deletion is performed by removing keys from the namespace dictionary.
    - Modifying ``locals()`` inside a function is not guaranteed to free memory.
      For reliable cleanup inside functions, store DataFrames in a dict and
      pass that dict as ``namespace``.
    - "Freed" means Python released the memory and can reuse it right away.
      Process RSS and available RAM may not change until later, because the
      operating system does not always reclaim freed memory immediately.
    - Creation cells guessed from the input history can be wrong when a
      DataFrame was created inside a function or loop, or under another name.
      Use ``track_dataframes()`` for exact times.
    - Smaller integer types store the same values, but arithmetic whose result
      exceeds the type's range overflows silently (``int8`` holds up to 127).

.. rubric:: Implementation Examples
    :class: rubric-large

The following examples demonstrate common and advanced usage patterns for
``del_inactive_dataframes``. Each example was run in a fresh notebook session
and recreates its own DataFrames, so behavior is isolated and easy to follow.
None of them pass ``namespace``: by default, the function inspects the notebook
that calls it.


Example 1: List Active DataFrames (No Deletion)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Inspect which DataFrames are currently active without deleting anything.

.. code-block:: python

    # Cell 1
    import numpy as np
    import pandas as pd

    # Cell 2
    from eda_toolkit import del_inactive_dataframes

    df = pd.DataFrame({"a": range(1_000)})
    df_main = pd.DataFrame({"a": range(10)})
    df_tmp = pd.DataFrame({"b": range(100)})

    # Cell 3
    del_inactive_dataframes(
        dfs_to_keep=["df"],
        del_dataframes=False,
    )

**Output**

.. code-block:: text

    ──────────────────────────────────────── Active DataFrames ─────────────────────────────────────────
         Current Active DataFrames     
    ┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃ Created        ┃
    ┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━┩
    │ df             │ cell 2 (guess) │
    │ df_main        │ cell 2 (guess) │
    │ df_tmp         │ cell 2 (guess) │
    └────────────────┴────────────────┘
    Cells marked (guess) are the last notebook cell that assigned the name, and can be wrong if the DataFrame was created inside a function or loop or renamed. Call track_dataframes() at the top of the notebook for exact times, or pass guess_created=False to skip guessing.

    {'active': ['df', 'df_main', 'df_tmp'],
     'to_delete': [],
     'deleted': [],
     'freed': [],
     'still_referenced': {},
     'remaining': [],
     'sizes_mb': {},
     'created': {'df': {'created': None, 'cell': 2, 'source': 'history'},
      'df_main': {'created': None, 'cell': 2, 'source': 'history'},
      'df_tmp': {'created': None, 'cell': 2, 'source': 'history'}},
     'dtype_savings': [],
     'dtype_suggestions': {},
     'colab_released': {'entries': 0, 'freed': None, 'mb': None},
     'used_rich': True,
     'memory': None}


Example 2: Delete Everything Except a Single DataFrame
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Remove all DataFrames except the one explicitly listed.

.. code-block:: python

    # Cell 1
    import numpy as np
    import pandas as pd

    # Cell 2
    from eda_toolkit import del_inactive_dataframes

    df = pd.DataFrame({"a": range(1_000)})
    df_main = pd.DataFrame({"a": range(10)})
    df_tmp = pd.DataFrame({"b": range(100)})

    # Cell 3
    summary = del_inactive_dataframes(
        dfs_to_keep=["df"],
        del_dataframes=True,
    )

**Output**

.. code-block:: text

    ──────────────────────────────────────── Active DataFrames ─────────────────────────────────────────
         Current Active DataFrames     
    ┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃ Created        ┃
    ┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━┩
    │ df             │ cell 2 (guess) │
    │ df_main        │ cell 2 (guess) │
    │ df_tmp         │ cell 2 (guess) │
    └────────────────┴────────────────┘
    Cells marked (guess) are the last notebook cell that assigned the name, and can be wrong if the DataFrame was created inside a function or loop or renamed. Call track_dataframes() at the top of the notebook for exact times, or pass guess_created=False to skip guessing.
    ──────────────────────────────────────── Planned Deletions ─────────────────────────────────────────
    DataFrames Marked 
       for Deletion   
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df_main        │
    │ df_tmp         │
    └────────────────┘
    ──────────────────────────────────────── Deleted DataFrames ────────────────────────────────────────
    Deleted DataFrames
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df_main        │
    │ df_tmp         │
    └────────────────┘
    ─────────────────────────────────────── Remaining DataFrames ───────────────────────────────────────
     Remaining Active 
        DataFrames    
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df             │
    └────────────────┘


Example 3: Dry Run (Preview Deletions)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Preview which DataFrames *would* be deleted without actually removing them.

.. code-block:: python

    # Cell 1
    import numpy as np
    import pandas as pd

    # Cell 2
    from eda_toolkit import del_inactive_dataframes

    df = pd.DataFrame({"a": range(1_000)})
    df_main = pd.DataFrame({"a": range(10)})
    df_tmp = pd.DataFrame({"b": range(100)})

    # Cell 3
    summary = del_inactive_dataframes(
        dfs_to_keep=["df"],
        del_dataframes=True,
        dry_run=True,
    )

**Output**

.. code-block:: text

    ──────────────────────────────────────── Active DataFrames ─────────────────────────────────────────
         Current Active DataFrames     
    ┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃ Created        ┃
    ┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━┩
    │ df             │ cell 2 (guess) │
    │ df_main        │ cell 2 (guess) │
    │ df_tmp         │ cell 2 (guess) │
    └────────────────┴────────────────┘
    Cells marked (guess) are the last notebook cell that assigned the name, and can be wrong if the DataFrame was created inside a function or loop or renamed. Call track_dataframes() at the top of the notebook for exact times, or pass guess_created=False to skip guessing.
    ──────────────────────────────────────── Planned Deletions ─────────────────────────────────────────
    DataFrames Marked 
       for Deletion   
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df_main        │
    │ df_tmp         │
    └────────────────┘
    Dry run enabled. No DataFrames were deleted.
    ─────────────────────────────────────── Remaining DataFrames ───────────────────────────────────────
     Remaining Active 
        DataFrames    
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df             │
    │ df_main        │
    │ df_tmp         │
    └────────────────┘

This mode is recommended before running destructive cleanup steps.


Example 4: Release DataFrames Held by the Notebook's Output Cache
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

When a cell displays a DataFrame, the notebook keeps a reference to it in its
output cache (``Out``, ``_``, ``_3``). Deleting the variable alone then frees
nothing. By default, the function reports this instead of claiming success.

.. code-block:: python

    # Cell 1
    import numpy as np
    import pandas as pd

    # Cell 2
    from eda_toolkit import del_inactive_dataframes

    df = pd.DataFrame({"a": range(1_000)})
    df_tmp = pd.DataFrame({"b": range(1_000_000)})

    # Cell 3
    df_tmp  # displaying it stores it in the output cache (Out[3])

    # Cell 4
    summary = del_inactive_dataframes(
        dfs_to_keep=["df"],
        del_dataframes=True,
    )

**Output**

.. code-block:: text

    ──────────────────────────────────────── Active DataFrames ─────────────────────────────────────────
         Current Active DataFrames     
    ┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃ Created        ┃
    ┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━┩
    │ df             │ cell 2 (guess) │
    │ df_tmp         │ cell 2 (guess) │
    └────────────────┴────────────────┘
    Cells marked (guess) are the last notebook cell that assigned the name, and can be wrong if the DataFrame was created inside a function or loop or renamed. Call track_dataframes() at the top of the notebook for exact times, or pass guess_created=False to skip guessing.
    ──────────────────────────────────────── Planned Deletions ─────────────────────────────────────────
    DataFrames Marked 
       for Deletion   
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df_tmp         │
    └────────────────┘
    ──────────────────────────────────────── Deleted DataFrames ────────────────────────────────────────
    Deleted DataFrames
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df_tmp         │
    └────────────────┘
                                        Deleted But Still in Memory                                     
    ┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃ Still referenced by                                                             ┃
    ┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
    │ df_tmp         │ variable '_'; variable '_3'; IPython output cache Out[3]; IPython display hook  │
    │                │ (_); IPython previous cell result                                               │
    └────────────────┴─────────────────────────────────────────────────────────────────────────────────┘
    Rerun with include_ipython_cache=True to release DataFrames held by the notebook's display caches.
    ─────────────────────────────────────── Remaining DataFrames ───────────────────────────────────────
     Remaining Active 
        DataFrames    
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df             │
    └────────────────┘

With ``include_ipython_cache=True``, the cache entries are deleted as well and
the memory is released. In Google Colab, this also releases Colab's copy of the
last displayed DataFrame.

.. code-block:: python

    # Cell 1
    import numpy as np
    import pandas as pd

    # Cell 2
    from eda_toolkit import del_inactive_dataframes

    df = pd.DataFrame({"a": range(1_000)})
    df_tmp = pd.DataFrame({"b": range(1_000_000)})

    # Cell 3
    df_tmp  # displaying it stores it in the output cache (Out[3])

    # Cell 4
    summary = del_inactive_dataframes(
        dfs_to_keep=["df"],
        del_dataframes=True,
        include_ipython_cache=True,
    )

**Output**

.. code-block:: text

    ──────────────────────────────────────── Active DataFrames ─────────────────────────────────────────
         Current Active DataFrames     
    ┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃ Created        ┃
    ┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━┩
    │ df             │ cell 2 (guess) │
    │ df_tmp         │ cell 2 (guess) │
    │ _              │ unknown        │
    │ _3             │ unknown        │
    └────────────────┴────────────────┘
    Cells marked (guess) are the last notebook cell that assigned the name, and can be wrong if the DataFrame was created inside a function or loop or renamed. Call track_dataframes() at the top of the notebook for exact times, or pass guess_created=False to skip guessing.
    ──────────────────────────────────────── Planned Deletions ─────────────────────────────────────────
    DataFrames Marked 
       for Deletion   
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ _              │
    │ _3             │
    │ df_tmp         │
    └────────────────┘
    ──────────────────────────────────────── Deleted DataFrames ────────────────────────────────────────
    Deleted DataFrames
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ _              │
    │ _3             │
    │ df_tmp         │
    └────────────────┘
    ─────────────────────────────────────── Remaining DataFrames ───────────────────────────────────────
     Remaining Active 
        DataFrames    
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df             │
    └────────────────┘


Example 5: Track DataFrame Memory Usage
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Report each DataFrame's size and the total DataFrame memory before and after
cleanup.

.. code-block:: python

    # Cell 1
    import numpy as np
    import pandas as pd

    # Cell 2
    from eda_toolkit import del_inactive_dataframes

    df = pd.DataFrame({"a": range(1_000)})
    df_main = pd.DataFrame({"a": range(1_000_000)})
    df_tmp = pd.DataFrame({"b": np.random.rand(2_000_000)})

    # Cell 3
    summary = del_inactive_dataframes(
        dfs_to_keep=["df"],
        del_dataframes=True,
        track_memory=True,
    )

**Output**

.. code-block:: text

    ──────────────────────────────────────── Active DataFrames ─────────────────────────────────────────
               Current Active DataFrames           
    ┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃ Size (MB) ┃ Created        ┃
    ┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━━━━━┩
    │ df             │       0.0 │ cell 2 (guess) │
    │ df_main        │       7.6 │ cell 2 (guess) │
    │ df_tmp         │      15.3 │ cell 2 (guess) │
    └────────────────┴───────────┴────────────────┘
    Cells marked (guess) are the last notebook cell that assigned the name, and can be wrong if the DataFrame was created inside a function or loop or renamed. Call track_dataframes() at the top of the notebook for exact times, or pass guess_created=False to skip guessing.
    ──────────────────────────────────────── Planned Deletions ─────────────────────────────────────────
    DataFrames Marked 
       for Deletion   
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df_main        │
    │ df_tmp         │
    └────────────────┘
    ──────────────────────────────────────── Deleted DataFrames ────────────────────────────────────────
    Deleted DataFrames
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df_main        │
    │ df_tmp         │
    └────────────────┘
    ─────────────────────────────────────── Remaining DataFrames ───────────────────────────────────────
     Remaining Active 
        DataFrames    
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df             │
    └────────────────┘
    ────────────────────────────────────────────── Memory ──────────────────────────────────────────────
                     Memory Usage (MB)                  
    ┏━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━┳━━━━━━━┓
    ┃ Metric                  ┃ Before ┃ After ┃ Delta ┃
    ┡━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━╇━━━━━━━┩
    │ DataFrames in namespace │   22.9 │   0.0 │ -22.9 │
    └─────────────────────────┴────────┴───────┴───────┘
    Freed by Python (confirmed): 22.9 MB. Python can reuse this memory right away; the operating system may not show it in Process RSS or Available RAM until later.

Sizes use ``pandas.DataFrame.memory_usage(deep=True)``.


Example 6: Track DataFrame Memory, Process RSS, and Available RAM
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Also report process-level RSS and the system's available RAM, the headroom left
before a session runs out of memory.

.. code-block:: python

    # Cell 1
    import numpy as np
    import pandas as pd

    # Cell 2
    from eda_toolkit import del_inactive_dataframes

    df = pd.DataFrame({"a": range(1_000)})
    df_main = pd.DataFrame({"a": range(1_000_000)})
    df_tmp = pd.DataFrame({"b": np.random.rand(2_000_000)})

    # Cell 3
    summary = del_inactive_dataframes(
        dfs_to_keep=["df"],
        del_dataframes=True,
        track_memory=True,
        memory_mode="all",
    )

**Output**

.. code-block:: text

    ──────────────────────────────────────── Active DataFrames ─────────────────────────────────────────
               Current Active DataFrames           
    ┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃ Size (MB) ┃ Created        ┃
    ┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━━━━━┩
    │ df             │       0.0 │ cell 2 (guess) │
    │ df_main        │       7.6 │ cell 2 (guess) │
    │ df_tmp         │      15.3 │ cell 2 (guess) │
    └────────────────┴───────────┴────────────────┘
    Cells marked (guess) are the last notebook cell that assigned the name, and can be wrong if the DataFrame was created inside a function or loop or renamed. Call track_dataframes() at the top of the notebook for exact times, or pass guess_created=False to skip guessing.
    ──────────────────────────────────────── Planned Deletions ─────────────────────────────────────────
    DataFrames Marked 
       for Deletion   
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df_main        │
    │ df_tmp         │
    └────────────────┘
    ──────────────────────────────────────── Deleted DataFrames ────────────────────────────────────────
    Deleted DataFrames
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df_main        │
    │ df_tmp         │
    └────────────────┘
    ─────────────────────────────────────── Remaining DataFrames ───────────────────────────────────────
     Remaining Active 
        DataFrames    
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df             │
    └────────────────┘
    ────────────────────────────────────────────── Memory ──────────────────────────────────────────────
                       Memory Usage (MB)                   
    ┏━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━┳━━━━━━━┓
    ┃ Metric                  ┃  Before ┃   After ┃ Delta ┃
    ┡━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━╇━━━━━━━┩
    │ Process RSS             │   220.7 │   220.9 │  +0.2 │
    │ Available RAM           │ 7,435.0 │ 7,435.0 │  +0.0 │
    │ DataFrames in namespace │    22.9 │     0.0 │ -22.9 │
    └─────────────────────────┴─────────┴─────────┴───────┘
    Freed by Python (confirmed): 22.9 MB. Python can reuse this memory right away; the operating system may not show it in Process RSS or Available RAM until later.

Process RSS and available RAM require ``psutil``, and may not change right away
even after the memory is freed.


Example 7: Programmatic Usage (No Console Output)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Suppress console output and consume the returned summary dictionary directly.

.. code-block:: python

    # Cell 1
    import numpy as np
    import pandas as pd

    # Cell 2
    from eda_toolkit import del_inactive_dataframes

    df_main = pd.DataFrame({"a": range(10)})
    df_tmp = pd.DataFrame({"b": range(100)})

    # Cell 3
    summary = del_inactive_dataframes(
        ["df_main"],
        del_dataframes=True,
        track_memory=True,
        verbose=False,
    )

    print(summary)

**Output**

.. code-block:: text

    {'active': ['df_main', 'df_tmp'], 'to_delete': ['df_tmp'], 'deleted': ['df_tmp'], 'freed': ['df_tmp'], 'still_referenced': {}, 'remaining': ['df_main'], 'sizes_mb': {'df_main': 0.000202178955078125, 'df_tmp': 0.000888824462890625}, 'created': {'df_main': {'created': None, 'cell': 2, 'source': 'history'}, 'df_tmp': {'created': None, 'cell': 2, 'source': 'history'}}, 'dtype_savings': [], 'dtype_suggestions': {}, 'colab_released': {'entries': 0, 'freed': None, 'mb': None}, 'used_rich': True, 'memory': {'dataframes_mb': {'before': 0.00109100341796875, 'after': 0.000202178955078125, 'delta': -0.000888824462890625}, 'freed_mb': 0.000888824462890625, 'mode': 'dataframes'}}

This pattern is useful in pipelines, automated scripts, and testing workflows.


Example 8: A Deleted DataFrame That Is Still in Memory
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A Series taken from a DataFrame can share its data. Deleting the DataFrame then
leaves the data in memory, and the function reports which variable is holding it.

.. code-block:: python

    # Cell 1
    import numpy as np
    import pandas as pd

    # Cell 2
    from eda_toolkit import del_inactive_dataframes

    df = pd.DataFrame({"a": range(1_000)})
    df_big = pd.DataFrame({"x": np.random.rand(2_000_000)})
    x_col = df_big["x"]  # a Series that shares df_big's data

    # Cell 3
    summary = del_inactive_dataframes(
        dfs_to_keep=["df"],
        del_dataframes=True,
        track_memory=True,
    )

**Output**

.. code-block:: text

    ──────────────────────────────────────── Active DataFrames ─────────────────────────────────────────
               Current Active DataFrames           
    ┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃ Size (MB) ┃ Created        ┃
    ┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━━━━━┩
    │ df             │       0.0 │ cell 2 (guess) │
    │ df_big         │      15.3 │ cell 2 (guess) │
    └────────────────┴───────────┴────────────────┘
    Cells marked (guess) are the last notebook cell that assigned the name, and can be wrong if the DataFrame was created inside a function or loop or renamed. Call track_dataframes() at the top of the notebook for exact times, or pass guess_created=False to skip guessing.
    ──────────────────────────────────────── Planned Deletions ─────────────────────────────────────────
    DataFrames Marked 
       for Deletion   
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df_big         │
    └────────────────┘
    ──────────────────────────────────────── Deleted DataFrames ────────────────────────────────────────
    Deleted DataFrames
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df_big         │
    └────────────────┘
                  Deleted But Still in Memory              
    ┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃ Still referenced by                ┃
    ┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
    │ df_big         │ variable 'x_col' (shares its data) │
    └────────────────┴────────────────────────────────────┘
    ─────────────────────────────────────── Remaining DataFrames ───────────────────────────────────────
     Remaining Active 
        DataFrames    
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df             │
    └────────────────┘
    ────────────────────────────────────────────── Memory ──────────────────────────────────────────────
                     Memory Usage (MB)                  
    ┏━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━┳━━━━━━━┓
    ┃ Metric                  ┃ Before ┃ After ┃ Delta ┃
    ┡━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━╇━━━━━━━┩
    │ DataFrames in namespace │   15.3 │   0.0 │ -15.3 │
    └─────────────────────────┴────────┴───────┴───────┘
    Freed by Python (confirmed): 0.0 MB. Python can reuse this memory right away; the operating system may not show it in Process RSS or Available RAM until later.

Deleting ``x_col`` as well (``del x_col``) releases the data.


Example 9: See When Each DataFrame Was Created
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Call ``track_dataframes()`` near the top of a notebook. Each DataFrame created
afterwards is stamped with its creation time and cell, and the active table lists
the oldest first, which makes intermediate DataFrames that have served their
purpose easy to spot. A DataFrame that existed before tracking started falls back
to a guess from the input history.

.. code-block:: python

    # Cell 1
    import numpy as np
    import pandas as pd

    # Cell 2
    from eda_toolkit import del_inactive_dataframes, track_dataframes

    df = pd.DataFrame({"a": range(1_000)})  # created before tracking starts

    # Cell 3
    track_dataframes()

    # Cell 4
    df_raw = pd.DataFrame({"x": np.random.rand(500_000)})

    # Cell 5
    df_clean = df_raw.dropna()

    # Cell 6
    df_model = df_clean.sample(1_000, random_state=0)

    # Cell 7
    summary = del_inactive_dataframes(
        dfs_to_keep=["df", "df_model"],
        dry_run=True,
        track_memory=True,
        sort_by="created",
    )

**Output**

.. code-block:: text

    ──────────────────────────────────────── Active DataFrames ─────────────────────────────────────────
                      Current Active DataFrames                  
    ┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃ Size (MB) ┃ Created                      ┃
    ┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
    │ df             │       0.0 │ cell 2 (guess)               │
    │ df_raw         │       3.8 │ 2026-12-19 10:18:25 (cell 4) │
    │ df_clean       │       3.8 │ 2026-12-19 10:18:25 (cell 5) │
    │ df_model       │       0.0 │ 2026-12-19 10:18:25 (cell 6) │
    └────────────────┴───────────┴──────────────────────────────┘
    Cells marked (guess) are the last notebook cell that assigned the name, and can be wrong if the DataFrame was created inside a function or loop or renamed. Call track_dataframes() at the top of the notebook for exact times, or pass guess_created=False to skip guessing.
    ──────────────────────────────────────── Planned Deletions ─────────────────────────────────────────
    DataFrames Marked 
       for Deletion   
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df_clean       │
    │ df_raw         │
    └────────────────┘
    Dry run enabled. No DataFrames were deleted.
    ─────────────────────────────────────── Remaining DataFrames ───────────────────────────────────────
     Remaining Active 
        DataFrames    
    ┏━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃
    ┡━━━━━━━━━━━━━━━━┩
    │ df             │
    │ df_clean       │
    │ df_model       │
    │ df_raw         │
    └────────────────┘
    ────────────────────────────────────────────── Memory ──────────────────────────────────────────────
                     Memory Usage (MB)                  
    ┏━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━┳━━━━━━━┓
    ┃ Metric                  ┃ Before ┃ After ┃ Delta ┃
    ┡━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━╇━━━━━━━┩
    │ DataFrames in namespace │    7.7 │   7.7 │  +0.0 │
    └─────────────────────────┴────────┴───────┴───────┘


Example 10: Estimate Savings from Cheaper Column Types
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Estimate how much memory the DataFrames you keep would save with cheaper column
types. Nothing is converted; the lossless suggestions are returned so you can
apply them one column at a time.

.. code-block:: python

    # Cell 1
    import numpy as np
    import pandas as pd

    # Cell 2
    from eda_toolkit import del_inactive_dataframes

    n = 100_000
    rng = np.random.default_rng(0)
    df = pd.DataFrame(
        {
            "state": rng.choice(["CA", "NY", "TX", "FL"], n),
            "age": rng.integers(18, 90, n),
            "visits": rng.integers(0, 20, n).astype(float),
            "score": rng.normal(50, 10, n),
        }
    )

    # Cell 3
    summary = del_inactive_dataframes(
        dfs_to_keep=["df"],
        suggest_dtypes=True,
    )

    # Cell 4
    summary["dtype_suggestions"]

**Output**

.. code-block:: text

    ──────────────────────────────────────── Active DataFrames ─────────────────────────────────────────
         Current Active DataFrames     
    ┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┓
    ┃ DataFrame Name ┃ Created        ┃
    ┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━┩
    │ df             │ cell 2 (guess) │
    └────────────────┴────────────────┘
    Cells marked (guess) are the last notebook cell that assigned the name, and can be wrong if the DataFrame was created inside a function or loop or renamed. Call track_dataframes() at the top of the notebook for exact times, or pass guess_created=False to skip guessing.
    ─────────────────────────────────────────── Column Types ───────────────────────────────────────────
                                Column Type Savings (estimated)                            
    ┏━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━┓
    ┃ DataFrame ┃ Column ┃ From    ┃ To              ┃ Now (MB) ┃ After (MB) ┃ Saves (MB) ┃
    ┡━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━┩
    │ df        │ state  │ str     │ category        │      4.9 │        0.1 │        4.8 │
    │ df        │ age    │ int64   │ int8            │      0.8 │        0.1 │        0.7 │
    │ df        │ visits │ float64 │ int8            │      0.8 │        0.1 │        0.7 │
    │ df        │ score  │ float64 │ float32 (lossy) │      0.8 │        0.4 │        0.4 │
    └───────────┴────────┴─────────┴─────────────────┴──────────┴────────────┴────────────┘
    Estimated savings: 6.1 MB without losing information, plus 0.4 MB more with float32 (lossy).
    Apply one column at a time to limit extra memory, for example: for col, dtype in summary['dtype_suggestions']['df'].items(): df[col] = df[col].astype(dtype)
    {'df': {'state': 'category', 'age': 'int8', 'visits': 'int8'}}

To apply the lossless suggestions:

.. code-block:: python

    for col, dtype in summary["dtype_suggestions"]["df"].items():
        df[col] = df[col].astype(dtype)


**When to Use This Utility**

- Long-lived Jupyter notebooks with many intermediate DataFrames
- Cloud notebooks with limited RAM, such as Google Colab
- ETL pipelines with staged intermediate results
- Teaching environments where reproducibility and clarity matter
- Any workflow where memory pressure needs to be controlled explicitly

This function is intentionally conservative, explicit, and observable, favoring
safe cleanup over implicit or destructive behavior.


.. [1] Kohavi, R. (1996). *Census Income*. UCI Machine Learning Repository. `https://doi.org/10.24432/C5GP7S <https://doi.org/10.24432/C5GP7S>`_.

