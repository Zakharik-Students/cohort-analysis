# Cohort-analysis A SQL and Python cohort analysis that track the share
of customers who place a second order within
30, 60, and 90 days of their first order.
A heatmap compares results across monthly cohorts. 


# Progect structure

    data/
        orders.csv            # orders history
    sql/
        schema.sql            # table structure
        cohorts.sql           # calculation
    src/
        __init__.py
        config.py             # paths, settings and create engine
        loader.py             # check CSV, load in DB and get from
        transform.py          # transform raw df to result table
        heatmap.py            # create heatmap and save it
        cli.py                # get inp arguments and call mods
    output/                  
        cohort_summary.csv     
        cohort_heatmap.png
    main.py
    README.md
    .gitignore
    requirements.txt
    .env.example


# Requirements

    Python > 3.14.0
    PostgreSQL > 16
