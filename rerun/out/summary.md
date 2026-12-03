# Rerun: results so far

Finished jobs (of: vanilla 1 or 2, PCA 5, SPCA 5, AE_std 25, AE_shallow 25, UMAP 25 per dataset; AE_raw 5 on the paper's six):

| dataset          |   AE_raw |   AE_shallow |   AE_std |   PCA |   SPCA |   UMAP |   vanilla |
|:-----------------|---------:|-------------:|---------:|------:|-------:|-------:|----------:|
| Ionosphere       |        5 |           25 |       25 |     5 |      5 |     25 |         1 |
| Soybean          |        5 |           25 |       25 |     5 |      5 |     25 |         1 |
| Arrhythmia       |        5 |           25 |       25 |     5 |      5 |     25 |         1 |
| Mushroom         |        5 |           25 |       25 |     5 |      5 |     25 |         1 |
| Adult            |        5 |           25 |       25 |     5 |      5 |     25 |         1 |
| Indoor           |        5 |           25 |       25 |     5 |      5 |     25 |         1 |
| credit-g         |        0 |           25 |       25 |     5 |      5 |     25 |         1 |
| wdbc             |        0 |           25 |       25 |     5 |      5 |     25 |         1 |
| sonar            |        0 |           25 |       25 |     5 |      5 |     25 |         1 |
| spambase         |        0 |           25 |       25 |     5 |      5 |     25 |         1 |
| kr-vs-kp         |        0 |           25 |       25 |     5 |      5 |     25 |         1 |
| tic-tac-toe      |        0 |           25 |       25 |     5 |      5 |     25 |         1 |
| qsar-biodeg      |        0 |           25 |       25 |     5 |      5 |     25 |         1 |
| PhishingWebsites |        0 |           25 |       25 |     5 |      5 |     25 |         1 |
| churn            |        0 |           25 |       25 |     5 |      5 |     25 |         1 |
| madelon          |        0 |           25 |       25 |     5 |      5 |     25 |         1 |
| ozone-level-8hr  |        0 |           25 |       25 |     5 |      5 |     25 |         1 |
| hill-valley      |        0 |           25 |       25 |     5 |      5 |     25 |         1 |
| musk             |        0 |           25 |       25 |     5 |      5 |     25 |         1 |
| gina_agnostic    |        0 |           25 |       25 |     5 |      5 |     25 |         1 |
| Bioresponse      |        0 |           25 |       25 |     5 |      5 |     25 |         1 |
| clean1           |        0 |           25 |       25 |     5 |      5 |     25 |         1 |

## 1. Are the three exhaustive searches the same?

Max WRAcc identical for Apriori, Best-First and Depth-First Search in 246 of 246 jobs (Apriori vs Best-First) and 246 of 246 (Depth-First vs Best-First).

## 2. Linear against non-linear methods, equal number of components

Unit: dataset x k x search (Best-First, Beam). Seeded methods = mean over seeds. W/T/L of the first method. Wilcoxon: exact two-sided signed-rank. Only complete datasets count: all five k and, for seeded methods, all five seeds. DBI: lower is better, so the difference is second minus first and W still means the first method is better.

### PCA vs AE_std

| metric | units | W/T/L | median diff | Wilcoxon p | per dataset (mean over k and search) W/T/L | p |
|---|---|---|---|---|---|---|
| max_wracc | 220 | 155/1/64 | +0.0067 | 0.000 | 16/0/6 (22 datasets) | 0.004 |
| mean_wracc_positive | 220 | 139/0/81 | +0.0012 | 0.000 | 15/0/7 (22 datasets) | 0.030 |
| coverage | 220 | 97/1/122 | -0.0066 | 0.106 | 10/0/12 (22 datasets) | 0.353 |
| dbi | 220 | 128/0/92 | +0.5993 | 0.052 | 14/0/8 (22 datasets) | 0.524 |

### PCA vs AE_shallow

| metric | units | W/T/L | median diff | Wilcoxon p | per dataset (mean over k and search) W/T/L | p |
|---|---|---|---|---|---|---|
| max_wracc | 220 | 148/0/72 | +0.0058 | 0.000 | 14/0/8 (22 datasets) | 0.010 |
| mean_wracc_positive | 220 | 121/0/99 | +0.0005 | 0.004 | 15/0/7 (22 datasets) | 0.105 |
| coverage | 220 | 117/0/103 | +0.0032 | 0.814 | 13/0/9 (22 datasets) | 0.824 |
| dbi | 220 | 76/0/144 | -0.8886 | 0.001 | 9/0/13 (22 datasets) | 0.305 |

### PCA vs UMAP

| metric | units | W/T/L | median diff | Wilcoxon p | per dataset (mean over k and search) W/T/L | p |
|---|---|---|---|---|---|---|
| max_wracc | 220 | 144/0/76 | +0.0086 | 0.000 | 16/0/6 (22 datasets) | 0.017 |
| mean_wracc_positive | 220 | 126/0/94 | +0.0016 | 0.000 | 15/0/7 (22 datasets) | 0.042 |
| coverage | 220 | 97/0/123 | -0.0125 | 0.017 | 10/0/12 (22 datasets) | 0.198 |
| dbi | 220 | 83/0/137 | -1.3253 | 0.004 | 11/0/11 (22 datasets) | 0.824 |

### SPCA vs AE_std

| metric | units | W/T/L | median diff | Wilcoxon p | per dataset (mean over k and search) W/T/L | p |
|---|---|---|---|---|---|---|
| max_wracc | 220 | 149/0/71 | +0.0069 | 0.000 | 16/0/6 (22 datasets) | 0.002 |
| mean_wracc_positive | 220 | 148/0/72 | +0.0012 | 0.000 | 16/0/6 (22 datasets) | 0.033 |
| coverage | 220 | 101/1/118 | -0.0049 | 0.150 | 13/0/9 (22 datasets) | 0.633 |
| dbi | 220 | 100/0/120 | -0.2714 | 0.920 | 10/0/12 (22 datasets) | 0.874 |

### SPCA vs AE_shallow

| metric | units | W/T/L | median diff | Wilcoxon p | per dataset (mean over k and search) W/T/L | p |
|---|---|---|---|---|---|---|
| max_wracc | 220 | 144/0/76 | +0.0032 | 0.000 | 15/0/7 (22 datasets) | 0.013 |
| mean_wracc_positive | 220 | 106/0/114 | -0.0001 | 0.846 | 10/0/12 (22 datasets) | 0.633 |
| coverage | 220 | 122/1/97 | +0.0069 | 0.461 | 11/0/11 (22 datasets) | 0.924 |
| dbi | 220 | 54/0/166 | -2.0492 | 0.000 | 5/0/17 (22 datasets) | 0.025 |

### SPCA vs UMAP

| metric | units | W/T/L | median diff | Wilcoxon p | per dataset (mean over k and search) W/T/L | p |
|---|---|---|---|---|---|---|
| max_wracc | 220 | 140/0/80 | +0.0041 | 0.000 | 16/0/6 (22 datasets) | 0.033 |
| mean_wracc_positive | 220 | 121/0/99 | +0.0009 | 0.014 | 15/0/7 (22 datasets) | 0.113 |
| coverage | 220 | 112/1/107 | +0.0061 | 0.329 | 11/0/11 (22 datasets) | 0.588 |
| dbi | 220 | 68/0/152 | -2.5402 | 0.000 | 9/0/13 (22 datasets) | 0.726 |

### PCA vs SPCA

| metric | units | W/T/L | median diff | Wilcoxon p | per dataset (mean over k and search) W/T/L | p |
|---|---|---|---|---|---|---|
| max_wracc | 220 | 113/7/100 | +0.0003 | 0.373 | 12/0/10 (22 datasets) | 0.799 |
| mean_wracc_positive | 220 | 117/0/103 | +0.0002 | 0.053 | 11/0/11 (22 datasets) | 0.353 |
| coverage | 220 | 101/4/115 | -0.0020 | 0.360 | 9/0/13 (22 datasets) | 0.483 |
| dbi | 220 | 138/0/82 | +0.9296 | 0.002 | 12/0/10 (22 datasets) | 0.566 |

## 3. Does standardising the auto-encoder's input matter? (paper's number of components)

Max WRAcc, mean and range over 5 seeds. AE_raw = the paper's setup, AE_std = standardised input. PCA and SPCA at the same k for reference.

| dataset | k | search | AE_raw | AE_std | PCA | SPCA |
|---|---|---|---|---|---|---|
| Ionosphere | 5 | Best-First Search | 0.058 (0.049-0.069, n=5) | 0.060 (0.054-0.069, n=5) | 0.060 | 0.058 |
| Ionosphere | 5 | Beam Search | 0.143 (0.118-0.164, n=5) | 0.156 (0.147-0.172, n=5) | 0.146 | 0.123 |
| Mushroom | 5 | Best-First Search | 0.061 (0.042-0.077, n=5) | 0.081 (0.065-0.101, n=5) | 0.103 | 0.104 |
| Mushroom | 5 | Beam Search | 0.157 (0.133-0.180, n=5) | 0.169 (0.136-0.184, n=5) | 0.189 | 0.192 |
| Adult | 3 | Best-First Search | 0.020 (0.005-0.033, n=5) | 0.045 (0.039-0.065, n=5) | 0.072 | 0.056 |
| Adult | 3 | Beam Search | 0.025 (0.013-0.036, n=5) | 0.083 (0.076-0.092, n=5) | 0.101 | 0.098 |
| Soybean | 6 | Best-First Search | 0.072 (0.057-0.085, n=5) | 0.080 (0.066-0.089, n=5) | 0.072 | 0.076 |
| Soybean | 6 | Beam Search | 0.201 (0.199-0.203, n=5) | 0.200 (0.181-0.213, n=5) | 0.222 | 0.205 |
| Arrhythmia | 5 | Best-First Search | 0.056 (0.044-0.065, n=5) | 0.051 (0.046-0.063, n=5) | 0.060 | 0.060 |
| Arrhythmia | 5 | Beam Search | 0.057 (0.047-0.065, n=5) | 0.053 (0.047-0.064, n=5) | 0.072 | 0.066 |
| Indoor | 4 | Best-First Search | 0.099 (0.077-0.107, n=5) | 0.082 (0.063-0.096, n=5) | 0.107 | 0.107 |
| Indoor | 4 | Beam Search | 0.192 (0.168-0.215, n=5) | 0.200 (0.189-0.218, n=5) | 0.229 | 0.239 |

## 4. Number of components: max WRAcc by k

### Best-First Search

|                                    |     3 |     4 |     5 |     6 |     7 |
|:-----------------------------------|------:|------:|------:|------:|------:|
| ('Ionosphere', 'AE_shallow')       | 0.05  | 0.054 | 0.056 | 0.053 | 0.058 |
| ('Ionosphere', 'AE_std')           | 0.056 | 0.057 | 0.06  | 0.058 | 0.057 |
| ('Ionosphere', 'PCA')              | 0.06  | 0.06  | 0.06  | 0.06  | 0.06  |
| ('Ionosphere', 'SPCA')             | 0.056 | 0.056 | 0.058 | 0.06  | 0.049 |
| ('Ionosphere', 'UMAP')             | 0.056 | 0.055 | 0.059 | 0.06  | 0.059 |
| ('Soybean', 'AE_shallow')          | 0.092 | 0.086 | 0.089 | 0.085 | 0.084 |
| ('Soybean', 'AE_std')              | 0.074 | 0.074 | 0.078 | 0.08  | 0.082 |
| ('Soybean', 'PCA')                 | 0.064 | 0.064 | 0.072 | 0.072 | 0.072 |
| ('Soybean', 'SPCA')                | 0.079 | 0.098 | 0.091 | 0.076 | 0.094 |
| ('Soybean', 'UMAP')                | 0.082 | 0.088 | 0.095 | 0.094 | 0.092 |
| ('Arrhythmia', 'AE_shallow')       | 0.053 | 0.057 | 0.052 | 0.056 | 0.055 |
| ('Arrhythmia', 'AE_std')           | 0.049 | 0.054 | 0.051 | 0.055 | 0.062 |
| ('Arrhythmia', 'PCA')              | 0.051 | 0.06  | 0.06  | 0.06  | 0.06  |
| ('Arrhythmia', 'SPCA')             | 0.039 | 0.068 | 0.06  | 0.06  | 0.056 |
| ('Arrhythmia', 'UMAP')             | 0.03  | 0.029 | 0.031 | 0.034 | 0.033 |
| ('Mushroom', 'AE_shallow')         | 0.095 | 0.084 | 0.091 | 0.094 | 0.095 |
| ('Mushroom', 'AE_std')             | 0.085 | 0.084 | 0.081 | 0.091 | 0.094 |
| ('Mushroom', 'PCA')                | 0.103 | 0.103 | 0.103 | 0.103 | 0.103 |
| ('Mushroom', 'SPCA')               | 0.104 | 0.104 | 0.104 | 0.104 | 0.104 |
| ('Mushroom', 'UMAP')               | 0.061 | 0.057 | 0.065 | 0.066 | 0.067 |
| ('Adult', 'AE_shallow')            | 0.051 | 0.055 | 0.056 | 0.046 | 0.043 |
| ('Adult', 'AE_std')                | 0.045 | 0.046 | 0.044 | 0.054 | 0.048 |
| ('Adult', 'PCA')                   | 0.072 | 0.072 | 0.072 | 0.072 | 0.072 |
| ('Adult', 'SPCA')                  | 0.056 | 0.054 | 0.055 | 0.054 | 0.055 |
| ('Adult', 'UMAP')                  | 0.014 | 0.013 | 0.016 | 0.015 | 0.014 |
| ('Indoor', 'AE_shallow')           | 0.097 | 0.098 | 0.103 | 0.103 | 0.099 |
| ('Indoor', 'AE_std')               | 0.095 | 0.082 | 0.091 | 0.097 | 0.079 |
| ('Indoor', 'PCA')                  | 0.107 | 0.107 | 0.107 | 0.107 | 0.107 |
| ('Indoor', 'SPCA')                 | 0.107 | 0.107 | 0.1   | 0.107 | 0.102 |
| ('Indoor', 'UMAP')                 | 0.068 | 0.08  | 0.069 | 0.083 | 0.068 |
| ('credit-g', 'AE_shallow')         | 0.028 | 0.032 | 0.031 | 0.031 | 0.031 |
| ('credit-g', 'AE_std')             | 0.026 | 0.032 | 0.033 | 0.03  | 0.03  |
| ('credit-g', 'PCA')                | 0.043 | 0.043 | 0.043 | 0.043 | 0.043 |
| ('credit-g', 'SPCA')               | 0.03  | 0.029 | 0.03  | 0.037 | 0.043 |
| ('credit-g', 'UMAP')               | 0.025 | 0.033 | 0.029 | 0.036 | 0.031 |
| ('wdbc', 'AE_shallow')             | 0.123 | 0.122 | 0.122 | 0.123 | 0.122 |
| ('wdbc', 'AE_std')                 | 0.112 | 0.116 | 0.118 | 0.118 | 0.122 |
| ('wdbc', 'PCA')                    | 0.12  | 0.12  | 0.12  | 0.12  | 0.12  |
| ('wdbc', 'SPCA')                   | 0.126 | 0.126 | 0.126 | 0.126 | 0.124 |
| ('wdbc', 'UMAP')                   | 0.125 | 0.125 | 0.125 | 0.125 | 0.125 |
| ('sonar', 'AE_shallow')            | 0.057 | 0.054 | 0.063 | 0.076 | 0.07  |
| ('sonar', 'AE_std')                | 0.063 | 0.067 | 0.061 | 0.055 | 0.064 |
| ('sonar', 'PCA')                   | 0.055 | 0.055 | 0.055 | 0.055 | 0.055 |
| ('sonar', 'SPCA')                  | 0.057 | 0.076 | 0.076 | 0.076 | 0.076 |
| ('sonar', 'UMAP')                  | 0.067 | 0.069 | 0.074 | 0.081 | 0.083 |
| ('spambase', 'AE_shallow')         | 0.095 | 0.08  | 0.085 | 0.083 | 0.087 |
| ('spambase', 'AE_std')             | 0.087 | 0.086 | 0.084 | 0.088 | 0.088 |
| ('spambase', 'PCA')                | 0.106 | 0.106 | 0.106 | 0.106 | 0.106 |
| ('spambase', 'SPCA')               | 0.106 | 0.104 | 0.104 | 0.1   | 0.1   |
| ('spambase', 'UMAP')               | 0.082 | 0.101 | 0.105 | 0.095 | 0.095 |
| ('kr-vs-kp', 'AE_shallow')         | 0.045 | 0.036 | 0.043 | 0.04  | 0.044 |
| ('kr-vs-kp', 'AE_std')             | 0.053 | 0.053 | 0.042 | 0.044 | 0.051 |
| ('kr-vs-kp', 'PCA')                | 0.029 | 0.035 | 0.035 | 0.052 | 0.052 |
| ('kr-vs-kp', 'SPCA')               | 0.03  | 0.042 | 0.037 | 0.052 | 0.077 |
| ('kr-vs-kp', 'UMAP')               | 0.038 | 0.039 | 0.041 | 0.043 | 0.05  |
| ('tic-tac-toe', 'AE_shallow')      | 0.028 | 0.027 | 0.031 | 0.038 | 0.039 |
| ('tic-tac-toe', 'AE_std')          | 0.035 | 0.032 | 0.032 | 0.03  | 0.036 |
| ('tic-tac-toe', 'PCA')             | 0.009 | 0.047 | 0.047 | 0.057 | 0.057 |
| ('tic-tac-toe', 'SPCA')            | 0.007 | 0.047 | 0.047 | 0.057 | 0.057 |
| ('tic-tac-toe', 'UMAP')            | 0.022 | 0.025 | 0.026 | 0.026 | 0.027 |
| ('qsar-biodeg', 'AE_shallow')      | 0.056 | 0.06  | 0.052 | 0.068 | 0.064 |
| ('qsar-biodeg', 'AE_std')          | 0.061 | 0.053 | 0.054 | 0.055 | 0.059 |
| ('qsar-biodeg', 'PCA')             | 0.062 | 0.062 | 0.062 | 0.062 | 0.062 |
| ('qsar-biodeg', 'SPCA')            | 0.063 | 0.067 | 0.066 | 0.051 | 0.057 |
| ('qsar-biodeg', 'UMAP')            | 0.055 | 0.063 | 0.053 | 0.054 | 0.071 |
| ('PhishingWebsites', 'AE_shallow') | 0.076 | 0.099 | 0.083 | 0.096 | 0.081 |
| ('PhishingWebsites', 'AE_std')     | 0.087 | 0.083 | 0.081 | 0.099 | 0.094 |
| ('PhishingWebsites', 'PCA')        | 0.102 | 0.102 | 0.102 | 0.102 | 0.102 |
| ('PhishingWebsites', 'SPCA')       | 0.104 | 0.111 | 0.111 | 0.111 | 0.111 |
| ('PhishingWebsites', 'UMAP')       | 0.044 | 0.058 | 0.057 | 0.058 | 0.061 |
| ('churn', 'AE_shallow')            | 0.026 | 0.029 | 0.028 | 0.034 | 0.036 |
| ('churn', 'AE_std')                | 0.026 | 0.031 | 0.031 | 0.035 | 0.039 |
| ('churn', 'PCA')                   | 0.041 | 0.041 | 0.041 | 0.041 | 0.041 |
| ('churn', 'SPCA')                  | 0.039 | 0.041 | 0.043 | 0.037 | 0.036 |
| ('churn', 'UMAP')                  | 0.042 | 0.043 | 0.046 | 0.045 | 0.044 |
| ('madelon', 'AE_shallow')          | 0.029 | 0.024 | 0.021 | 0.023 | 0.022 |
| ('madelon', 'AE_std')              | 0.027 | 0.027 | 0.024 | 0.025 | 0.027 |
| ('madelon', 'PCA')                 | 0.032 | 0.032 | 0.032 | 0.032 | 0.032 |
| ('madelon', 'SPCA')                | 0.03  | 0.028 | 0.027 | 0.027 | 0.027 |
| ('madelon', 'UMAP')                | 0.014 | 0.016 | 0.015 | 0.016 | 0.016 |
| ('ozone-level-8hr', 'AE_shallow')  | 0.025 | 0.023 | 0.022 | 0.03  | 0.022 |
| ('ozone-level-8hr', 'AE_std')      | 0.025 | 0.022 | 0.026 | 0.023 | 0.022 |
| ('ozone-level-8hr', 'PCA')         | 0.019 | 0.019 | 0.019 | 0.019 | 0.019 |
| ('ozone-level-8hr', 'SPCA')        | 0.017 | 0.026 | 0.026 | 0.022 | 0.022 |
| ('ozone-level-8hr', 'UMAP')        | 0.024 | 0.024 | 0.025 | 0.024 | 0.024 |
| ('hill-valley', 'AE_shallow')      | 0.014 | 0.013 | 0.016 | 0.015 | 0.016 |
| ('hill-valley', 'AE_std')          | 0.014 | 0.014 | 0.013 | 0.013 | 0.013 |
| ('hill-valley', 'PCA')             | 0.016 | 0.016 | 0.038 | 0.038 | 0.067 |
| ('hill-valley', 'SPCA')            | 0.015 | 0.015 | 0.015 | 0.015 | 0.015 |
| ('hill-valley', 'UMAP')            | 0.015 | 0.015 | 0.014 | 0.014 | 0.015 |
| ('musk', 'AE_shallow')             | 0.031 | 0.038 | 0.044 | 0.041 | 0.042 |
| ('musk', 'AE_std')                 | 0.032 | 0.032 | 0.032 | 0.033 | 0.033 |
| ('musk', 'PCA')                    | 0.029 | 0.029 | 0.029 | 0.029 | 0.029 |
| ('musk', 'SPCA')                   | 0.026 | 0.026 | 0.029 | 0.042 | 0.032 |
| ('musk', 'UMAP')                   | 0.05  | 0.048 | 0.05  | 0.057 | 0.052 |
| ('gina_agnostic', 'AE_shallow')    | 0.058 | 0.064 | 0.06  | 0.064 | 0.052 |
| ('gina_agnostic', 'AE_std')        | 0.064 | 0.057 | 0.059 | 0.071 | 0.064 |
| ('gina_agnostic', 'PCA')           | 0.059 | 0.059 | 0.059 | 0.059 | 0.071 |
| ('gina_agnostic', 'SPCA')          | 0.07  | 0.07  | 0.07  | 0.062 | 0.078 |
| ('gina_agnostic', 'UMAP')          | 0.058 | 0.065 | 0.059 | 0.069 | 0.063 |
| ('Bioresponse', 'AE_shallow')      | 0.032 | 0.028 | 0.033 | 0.028 | 0.033 |
| ('Bioresponse', 'AE_std')          | 0.027 | 0.026 | 0.03  | 0.03  | 0.033 |
| ('Bioresponse', 'PCA')             | 0.029 | 0.029 | 0.029 | 0.029 | 0.029 |
| ('Bioresponse', 'SPCA')            | 0.035 | 0.034 | 0.035 | 0.027 | 0.035 |
| ('Bioresponse', 'UMAP')            | 0.028 | 0.032 | 0.033 | 0.032 | 0.032 |
| ('clean1', 'AE_shallow')           | 0.048 | 0.045 | 0.049 | 0.046 | 0.051 |
| ('clean1', 'AE_std')               | 0.057 | 0.045 | 0.041 | 0.043 | 0.041 |
| ('clean1', 'PCA')                  | 0.027 | 0.048 | 0.054 | 0.054 | 0.054 |
| ('clean1', 'SPCA')                 | 0.035 | 0.046 | 0.067 | 0.062 | 0.052 |
| ('clean1', 'UMAP')                 | 0.054 | 0.065 | 0.054 | 0.064 | 0.064 |

### Beam Search

|                                    |     3 |     4 |     5 |     6 |     7 |
|:-----------------------------------|------:|------:|------:|------:|------:|
| ('Ionosphere', 'AE_shallow')       | 0.11  | 0.125 | 0.139 | 0.139 | 0.146 |
| ('Ionosphere', 'AE_std')           | 0.12  | 0.138 | 0.156 | 0.154 | 0.157 |
| ('Ionosphere', 'PCA')              | 0.141 | 0.141 | 0.146 | 0.149 | 0.161 |
| ('Ionosphere', 'SPCA')             | 0.118 | 0.118 | 0.123 | 0.169 | 0.14  |
| ('Ionosphere', 'UMAP')             | 0.11  | 0.119 | 0.121 | 0.115 | 0.119 |
| ('Soybean', 'AE_shallow')          | 0.215 | 0.214 | 0.219 | 0.216 | 0.22  |
| ('Soybean', 'AE_std')              | 0.21  | 0.207 | 0.194 | 0.2   | 0.201 |
| ('Soybean', 'PCA')                 | 0.222 | 0.222 | 0.222 | 0.222 | 0.222 |
| ('Soybean', 'SPCA')                | 0.227 | 0.227 | 0.208 | 0.205 | 0.205 |
| ('Soybean', 'UMAP')                | 0.178 | 0.192 | 0.205 | 0.193 | 0.21  |
| ('Arrhythmia', 'AE_shallow')       | 0.053 | 0.063 | 0.052 | 0.059 | 0.061 |
| ('Arrhythmia', 'AE_std')           | 0.051 | 0.056 | 0.053 | 0.056 | 0.067 |
| ('Arrhythmia', 'PCA')              | 0.057 | 0.072 | 0.072 | 0.072 | 0.072 |
| ('Arrhythmia', 'SPCA')             | 0.05  | 0.08  | 0.066 | 0.067 | 0.064 |
| ('Arrhythmia', 'UMAP')             | 0.05  | 0.048 | 0.057 | 0.055 | 0.057 |
| ('Mushroom', 'AE_shallow')         | 0.192 | 0.183 | 0.198 | 0.195 | 0.199 |
| ('Mushroom', 'AE_std')             | 0.162 | 0.164 | 0.169 | 0.172 | 0.177 |
| ('Mushroom', 'PCA')                | 0.189 | 0.189 | 0.189 | 0.207 | 0.207 |
| ('Mushroom', 'SPCA')               | 0.189 | 0.189 | 0.192 | 0.196 | 0.197 |
| ('Mushroom', 'UMAP')               | 0.085 | 0.105 | 0.113 | 0.122 | 0.131 |
| ('Adult', 'AE_shallow')            | 0.085 | 0.086 | 0.084 | 0.077 | 0.075 |
| ('Adult', 'AE_std')                | 0.083 | 0.08  | 0.08  | 0.081 | 0.078 |
| ('Adult', 'PCA')                   | 0.101 | 0.101 | 0.101 | 0.101 | 0.101 |
| ('Adult', 'SPCA')                  | 0.098 | 0.099 | 0.097 | 0.095 | 0.098 |
| ('Adult', 'UMAP')                  | 0.018 | 0.019 | 0.02  | 0.022 | 0.023 |
| ('Indoor', 'AE_shallow')           | 0.224 | 0.23  | 0.222 | 0.218 | 0.231 |
| ('Indoor', 'AE_std')               | 0.209 | 0.2   | 0.201 | 0.201 | 0.21  |
| ('Indoor', 'PCA')                  | 0.229 | 0.229 | 0.229 | 0.229 | 0.229 |
| ('Indoor', 'SPCA')                 | 0.239 | 0.239 | 0.228 | 0.221 | 0.208 |
| ('Indoor', 'UMAP')                 | 0.092 | 0.125 | 0.145 | 0.152 | 0.143 |
| ('credit-g', 'AE_shallow')         | 0.041 | 0.045 | 0.051 | 0.05  | 0.058 |
| ('credit-g', 'AE_std')             | 0.048 | 0.05  | 0.055 | 0.055 | 0.058 |
| ('credit-g', 'PCA')                | 0.069 | 0.069 | 0.069 | 0.069 | 0.069 |
| ('credit-g', 'SPCA')               | 0.052 | 0.069 | 0.066 | 0.066 | 0.068 |
| ('credit-g', 'UMAP')               | 0.053 | 0.053 | 0.06  | 0.059 | 0.062 |
| ('wdbc', 'AE_shallow')             | 0.201 | 0.198 | 0.196 | 0.197 | 0.193 |
| ('wdbc', 'AE_std')                 | 0.192 | 0.188 | 0.183 | 0.172 | 0.194 |
| ('wdbc', 'PCA')                    | 0.192 | 0.192 | 0.192 | 0.192 | 0.192 |
| ('wdbc', 'SPCA')                   | 0.185 | 0.182 | 0.186 | 0.19  | 0.18  |
| ('wdbc', 'UMAP')                   | 0.207 | 0.211 | 0.213 | 0.213 | 0.215 |
| ('sonar', 'AE_shallow')            | 0.118 | 0.126 | 0.127 | 0.126 | 0.116 |
| ('sonar', 'AE_std')                | 0.121 | 0.118 | 0.114 | 0.116 | 0.111 |
| ('sonar', 'PCA')                   | 0.141 | 0.141 | 0.148 | 0.148 | 0.148 |
| ('sonar', 'SPCA')                  | 0.114 | 0.116 | 0.121 | 0.124 | 0.13  |
| ('sonar', 'UMAP')                  | 0.116 | 0.117 | 0.113 | 0.121 | 0.127 |
| ('spambase', 'AE_shallow')         | 0.165 | 0.155 | 0.154 | 0.156 | 0.149 |
| ('spambase', 'AE_std')             | 0.147 | 0.145 | 0.139 | 0.148 | 0.136 |
| ('spambase', 'PCA')                | 0.17  | 0.17  | 0.17  | 0.17  | 0.17  |
| ('spambase', 'SPCA')               | 0.156 | 0.152 | 0.155 | 0.15  | 0.149 |
| ('spambase', 'UMAP')               | 0.15  | 0.166 | 0.165 | 0.155 | 0.156 |
| ('kr-vs-kp', 'AE_shallow')         | 0.049 | 0.053 | 0.059 | 0.06  | 0.07  |
| ('kr-vs-kp', 'AE_std')             | 0.057 | 0.059 | 0.057 | 0.083 | 0.082 |
| ('kr-vs-kp', 'PCA')                | 0.052 | 0.064 | 0.064 | 0.094 | 0.098 |
| ('kr-vs-kp', 'SPCA')               | 0.058 | 0.055 | 0.062 | 0.099 | 0.1   |
| ('kr-vs-kp', 'UMAP')               | 0.049 | 0.061 | 0.068 | 0.072 | 0.073 |
| ('tic-tac-toe', 'AE_shallow')      | 0.053 | 0.055 | 0.063 | 0.065 | 0.07  |
| ('tic-tac-toe', 'AE_std')          | 0.062 | 0.051 | 0.052 | 0.061 | 0.066 |
| ('tic-tac-toe', 'PCA')             | 0.026 | 0.087 | 0.087 | 0.094 | 0.094 |
| ('tic-tac-toe', 'SPCA')            | 0.03  | 0.091 | 0.091 | 0.092 | 0.093 |
| ('tic-tac-toe', 'UMAP')            | 0.038 | 0.04  | 0.042 | 0.045 | 0.047 |
| ('qsar-biodeg', 'AE_shallow')      | 0.111 | 0.111 | 0.123 | 0.129 | 0.129 |
| ('qsar-biodeg', 'AE_std')          | 0.112 | 0.107 | 0.124 | 0.119 | 0.122 |
| ('qsar-biodeg', 'PCA')             | 0.114 | 0.114 | 0.117 | 0.117 | 0.117 |
| ('qsar-biodeg', 'SPCA')            | 0.119 | 0.131 | 0.133 | 0.116 | 0.13  |
| ('qsar-biodeg', 'UMAP')            | 0.106 | 0.112 | 0.115 | 0.118 | 0.114 |
| ('PhishingWebsites', 'AE_shallow') | 0.129 | 0.147 | 0.141 | 0.154 | 0.135 |
| ('PhishingWebsites', 'AE_std')     | 0.152 | 0.156 | 0.146 | 0.164 | 0.164 |
| ('PhishingWebsites', 'PCA')        | 0.159 | 0.175 | 0.175 | 0.175 | 0.175 |
| ('PhishingWebsites', 'SPCA')       | 0.158 | 0.199 | 0.198 | 0.199 | 0.2   |
| ('PhishingWebsites', 'UMAP')       | 0.102 | 0.112 | 0.108 | 0.118 | 0.124 |
| ('churn', 'AE_shallow')            | 0.035 | 0.042 | 0.037 | 0.037 | 0.043 |
| ('churn', 'AE_std')                | 0.033 | 0.037 | 0.04  | 0.041 | 0.043 |
| ('churn', 'PCA')                   | 0.043 | 0.043 | 0.043 | 0.043 | 0.043 |
| ('churn', 'SPCA')                  | 0.04  | 0.042 | 0.044 | 0.04  | 0.04  |
| ('churn', 'UMAP')                  | 0.046 | 0.047 | 0.049 | 0.048 | 0.049 |
| ('madelon', 'AE_shallow')          | 0.048 | 0.048 | 0.044 | 0.04  | 0.042 |
| ('madelon', 'AE_std')              | 0.041 | 0.046 | 0.046 | 0.044 | 0.046 |
| ('madelon', 'PCA')                 | 0.052 | 0.052 | 0.052 | 0.052 | 0.052 |
| ('madelon', 'SPCA')                | 0.052 | 0.057 | 0.059 | 0.059 | 0.059 |
| ('madelon', 'UMAP')                | 0.032 | 0.031 | 0.034 | 0.035 | 0.031 |
| ('ozone-level-8hr', 'AE_shallow')  | 0.031 | 0.031 | 0.032 | 0.034 | 0.034 |
| ('ozone-level-8hr', 'AE_std')      | 0.029 | 0.031 | 0.033 | 0.033 | 0.032 |
| ('ozone-level-8hr', 'PCA')         | 0.031 | 0.031 | 0.031 | 0.031 | 0.031 |
| ('ozone-level-8hr', 'SPCA')        | 0.031 | 0.033 | 0.032 | 0.032 | 0.032 |
| ('ozone-level-8hr', 'UMAP')        | 0.029 | 0.028 | 0.031 | 0.03  | 0.029 |
| ('hill-valley', 'AE_shallow')      | 0.02  | 0.02  | 0.027 | 0.023 | 0.024 |
| ('hill-valley', 'AE_std')          | 0.021 | 0.023 | 0.023 | 0.024 | 0.024 |
| ('hill-valley', 'PCA')             | 0.025 | 0.05  | 0.052 | 0.052 | 0.124 |
| ('hill-valley', 'SPCA')            | 0.018 | 0.019 | 0.019 | 0.019 | 0.019 |
| ('hill-valley', 'UMAP')            | 0.019 | 0.024 | 0.025 | 0.026 | 0.026 |
| ('musk', 'AE_shallow')             | 0.056 | 0.064 | 0.062 | 0.068 | 0.067 |
| ('musk', 'AE_std')                 | 0.057 | 0.055 | 0.067 | 0.063 | 0.06  |
| ('musk', 'PCA')                    | 0.04  | 0.04  | 0.04  | 0.047 | 0.051 |
| ('musk', 'SPCA')                   | 0.043 | 0.043 | 0.044 | 0.049 | 0.058 |
| ('musk', 'UMAP')                   | 0.069 | 0.062 | 0.07  | 0.071 | 0.074 |
| ('gina_agnostic', 'AE_shallow')    | 0.091 | 0.093 | 0.095 | 0.093 | 0.102 |
| ('gina_agnostic', 'AE_std')        | 0.093 | 0.093 | 0.099 | 0.103 | 0.11  |
| ('gina_agnostic', 'PCA')           | 0.083 | 0.083 | 0.083 | 0.083 | 0.091 |
| ('gina_agnostic', 'SPCA')          | 0.093 | 0.093 | 0.093 | 0.103 | 0.124 |
| ('gina_agnostic', 'UMAP')          | 0.073 | 0.074 | 0.088 | 0.085 | 0.081 |
| ('Bioresponse', 'AE_shallow')      | 0.054 | 0.059 | 0.063 | 0.062 | 0.064 |
| ('Bioresponse', 'AE_std')          | 0.056 | 0.053 | 0.054 | 0.06  | 0.06  |
| ('Bioresponse', 'PCA')             | 0.04  | 0.049 | 0.049 | 0.049 | 0.055 |
| ('Bioresponse', 'SPCA')            | 0.037 | 0.048 | 0.047 | 0.054 | 0.066 |
| ('Bioresponse', 'UMAP')            | 0.06  | 0.068 | 0.069 | 0.069 | 0.07  |
| ('clean1', 'AE_shallow')           | 0.088 | 0.092 | 0.103 | 0.09  | 0.115 |
| ('clean1', 'AE_std')               | 0.088 | 0.1   | 0.11  | 0.11  | 0.104 |
| ('clean1', 'PCA')                  | 0.044 | 0.089 | 0.109 | 0.109 | 0.115 |
| ('clean1', 'SPCA')                 | 0.054 | 0.08  | 0.093 | 0.096 | 0.111 |
| ('clean1', 'UMAP')                 | 0.089 | 0.1   | 0.105 | 0.114 | 0.11  |

## 5. Against no reduction

| dataset | search | no reduction: max WRAcc | runtime | best reduced (method, k): max WRAcc | PCA at paper k (k=5 on the added datasets) | speed-up PCA |
|---|---|---|---|---|---|---|
| Ionosphere | Best-First Search | 0.069 | 0.7s | 0.060 (UMAP, k=6) | 0.060 | 28x |
| Ionosphere | Beam Search | 0.181 | 847.9s | 0.169 (SPCA, k=6) | 0.146 | 32x |
| Soybean | Best-First Search | 0.241 | 0.1s | 0.098 (SPCA, k=4) | 0.064 | 7x |
| Soybean | Beam Search | 0.250 | 397.9s | 0.227 (SPCA, k=3) | 0.222 | 25x |
| Arrhythmia | Best-First Search | 0.066 | 15.9s | 0.068 (SPCA, k=4) | 0.060 | 986x |
| Arrhythmia | Beam Search | 0.087 | 41858.8s | 0.080 (SPCA, k=4) | 0.072 | 2670x |
| Mushroom | Best-First Search | 0.182 | 0.8s | 0.104 (SPCA, k=4) | 0.103 | 13x |
| Mushroom | Beam Search | 0.234 | 393.2s | 0.207 (PCA, k=6) | 0.207 | 7x |
| Adult | Best-First Search | 0.095 | 2.2s | 0.072 (PCA, k=3) | 0.072 | 16x |
| Adult | Beam Search | 0.099 | 794.1s | 0.101 (PCA, k=3) | 0.101 | 15x |
| Indoor | Best-First Search | 0.107 | 60.4s | 0.107 (PCA, k=3) | 0.107 | 1206x |
| credit-g | Best-First Search | 0.055 | 0.3s | 0.043 (PCA, k=3) | 0.043 | 13x |
| credit-g | Beam Search | 0.079 | 425.7s | 0.069 (PCA, k=3) | 0.069 | 15x |
| wdbc | Best-First Search | 0.127 | 0.4s | 0.126 (SPCA, k=3) | 0.120 | 13x |
| wdbc | Beam Search | 0.201 | 812.4s | 0.215 (UMAP, k=7) | 0.192 | 21x |
| sonar | Best-First Search | 0.081 | 2.6s | 0.083 (UMAP, k=7) | 0.055 | 60x |
| sonar | Beam Search | 0.138 | 2908.5s | 0.148 (PCA, k=5) | 0.148 | 78x |
| spambase | Best-First Search | 0.117 | 0.9s | 0.106 (PCA, k=3) | 0.106 | 15x |
| spambase | Beam Search | 0.165 | 1907.8s | 0.170 (PCA, k=3) | 0.170 | 52x |
| kr-vs-kp | Best-First Search | 0.134 | 0.4s | 0.077 (SPCA, k=7) | 0.035 | 7x |
| kr-vs-kp | Beam Search | 0.134 | 434.5s | 0.100 (SPCA, k=7) | 0.064 | 11x |
| tic-tac-toe | Best-First Search | 0.077 | 0.0s | 0.057 (PCA, k=6) | 0.047 | 2x |
| tic-tac-toe | Beam Search | 0.077 | 51.4s | 0.094 (PCA, k=6) | 0.087 | 2x |
| qsar-biodeg | Best-First Search | 0.107 | 0.4s | 0.071 (UMAP, k=7) | 0.062 | 10x |
| qsar-biodeg | Beam Search | 0.137 | 1067.5s | 0.133 (SPCA, k=5) | 0.117 | 26x |
| PhishingWebsites | Best-First Search | 0.163 | 0.8s | 0.111 (SPCA, k=4) | 0.102 | 12x |
| PhishingWebsites | Beam Search | 0.194 | 411.1s | 0.200 (SPCA, k=7) | 0.175 | 12x |
| churn | Best-First Search | 0.041 | 0.6s | 0.046 (UMAP, k=5) | 0.041 | 16x |
| churn | Beam Search | 0.041 | 445.4s | 0.049 (UMAP, k=5) | 0.043 | 14x |
| madelon | Best-First Search | 0.035 | 333.4s | 0.032 (PCA, k=3) | 0.032 | 11081x |
| ozone-level-8hr | Best-First Search | 0.025 | 1.4s | 0.030 (AE_shallow, k=6) | 0.019 | 58x |
| ozone-level-8hr | Beam Search | 0.035 | 3581.5s | 0.034 (AE_shallow, k=7) | 0.031 | 125x |
| hill-valley | Best-First Search | 0.017 | 8.7s | 0.067 (PCA, k=7) | 0.038 | 398x |
| hill-valley | Beam Search | 0.021 | 5258.8s | 0.124 (PCA, k=7) | 0.052 | 189x |
| musk | Best-First Search | 0.055 | 11.8s | 0.057 (UMAP, k=6) | 0.029 | 359x |
| musk | Beam Search | 0.078 | 25751.0s | 0.074 (UMAP, k=7) | 0.040 | 767x |
| gina_agnostic | Best-First Search | 0.099 | 297.5s | 0.078 (SPCA, k=7) | 0.059 | 9244x |
| Bioresponse | Best-First Search | 0.120 | 470.9s | 0.035 (SPCA, k=7) | 0.029 | 15104x |
| clean1 | Best-First Search | 0.115 | 22.3s | 0.067 (SPCA, k=5) | 0.054 | 684x |
| clean1 | Beam Search | 0.229 | 24907.2s | 0.115 (PCA, k=7) | 0.109 | 787x |

## 6. Component scores (FCS with absolute value, FCSS), mean over k and seeds

|                                    |   fcs_abs |   fcs_as_coded |   fcss |   max_corr_between_components |   fit_seconds |   constant_components |
|:-----------------------------------|----------:|---------------:|-------:|------------------------------:|--------------:|----------------------:|
| ('Ionosphere', 'AE_raw')           |     0.634 |          0.533 |  0.128 |                         0.403 |         7.967 |                     0 |
| ('Ionosphere', 'AE_shallow')       |     0.672 |          0.515 |  0.108 |                         0.565 |         2.917 |                     0 |
| ('Ionosphere', 'AE_std')           |     0.643 |          0.481 |  0.116 |                         0.403 |         8.911 |                     0 |
| ('Ionosphere', 'PCA')              |     0.657 |          0.652 |  0.147 |                         0.173 |         0.002 |                     0 |
| ('Ionosphere', 'SPCA')             |     0.751 |          0.742 |  0.185 |                         0.316 |         1.754 |                     0 |
| ('Ionosphere', 'UMAP')             |     0.708 |          0.481 |  0.102 |                         0.883 |         3.153 |                     0 |
| ('Soybean', 'AE_raw')              |     0.639 |          0.612 |  0.155 |                         0.359 |         6.909 |                     0 |
| ('Soybean', 'AE_shallow')          |     0.644 |          0.613 |  0.161 |                         0.363 |         2.657 |                     0 |
| ('Soybean', 'AE_std')              |     0.621 |          0.605 |  0.156 |                         0.299 |         7.905 |                     0 |
| ('Soybean', 'PCA')                 |     0.624 |          0.612 |  0.141 |                         0.203 |         0.004 |                     0 |
| ('Soybean', 'SPCA')                |     0.711 |          0.709 |  0.221 |                         0.352 |         4.143 |                     0 |
| ('Soybean', 'UMAP')                |     0.711 |          0.653 |  0.172 |                         0.703 |         1.8   |                     0 |
| ('Arrhythmia', 'AE_raw')           |     0.694 |          0.636 |  0.343 |                         0.637 |        13.139 |                     0 |
| ('Arrhythmia', 'AE_shallow')       |     0.631 |          0.593 |  0.261 |                         0.375 |         3.813 |                     0 |
| ('Arrhythmia', 'AE_std')           |     0.626 |          0.608 |  0.263 |                         0.347 |        14.589 |                     0 |
| ('Arrhythmia', 'PCA')              |     0.729 |          0.729 |  0.274 |                         0.391 |         0.026 |                     0 |
| ('Arrhythmia', 'SPCA')             |     0.738 |          0.731 |  0.364 |                         0.296 |        19.829 |                     0 |
| ('Arrhythmia', 'UMAP')             |     0.663 |          0.635 |  0.362 |                         0.575 |         1.978 |                     0 |
| ('Mushroom', 'AE_raw')             |     0.623 |          0.613 |  0.239 |                         0.269 |       173.524 |                     0 |
| ('Mushroom', 'AE_shallow')         |     0.646 |          0.621 |  0.167 |                         0.442 |        49.884 |                     0 |
| ('Mushroom', 'AE_std')             |     0.607 |          0.595 |  0.214 |                         0.365 |       183.836 |                     0 |
| ('Mushroom', 'PCA')                |     0.695 |          0.69  |  0.234 |                         0.652 |         0.044 |                     0 |
| ('Mushroom', 'SPCA')               |     0.664 |          0.651 |  0.323 |                         0.251 |        28.323 |                     0 |
| ('Mushroom', 'UMAP')               |     0.333 |          0.307 |  0.409 |                         0.163 |        17.642 |                     0 |
| ('Adult', 'AE_raw')                |     0.951 |          0.593 |  0.911 |                         0.983 |      1020.99  |                     0 |
| ('Adult', 'AE_shallow')            |     0.486 |          0.449 |  0.365 |                         0.479 |       301.655 |                     0 |
| ('Adult', 'AE_std')                |     0.479 |          0.419 |  0.399 |                         0.271 |      1079.27  |                     0 |
| ('Adult', 'PCA')                   |     0.674 |          0.649 |  0.493 |                         0.332 |         0.43  |                     0 |
| ('Adult', 'SPCA')                  |     0.734 |          0.683 |  0.519 |                         0.136 |       155.839 |                     0 |
| ('Adult', 'UMAP')                  |     0.17  |          0.157 |  0.635 |                         0.063 |        98.118 |                     0 |
| ('Indoor', 'AE_raw')               |     0.48  |          0.426 |  0.468 |                         0.288 |       795.745 |                     0 |
| ('Indoor', 'AE_shallow')           |     0.478 |          0.413 |  0.411 |                         0.441 |       169.381 |                     0 |
| ('Indoor', 'AE_std')               |     0.444 |          0.39  |  0.433 |                         0.284 |       782.223 |                     0 |
| ('Indoor', 'PCA')                  |     0.514 |          0.447 |  0.452 |                         0.53  |         1.27  |                     0 |
| ('Indoor', 'SPCA')                 |     0.475 |          0.426 |  0.486 |                         0.324 |       546.488 |                     0 |
| ('Indoor', 'UMAP')                 |     0.35  |          0.311 |  0.546 |                         0.215 |        31.749 |                     0 |
| ('credit-g', 'AE_shallow')         |     0.451 |          0.425 |  0.219 |                         0.246 |         6.803 |                     0 |
| ('credit-g', 'AE_std')             |     0.433 |          0.407 |  0.208 |                         0.2   |        28.605 |                     0 |
| ('credit-g', 'PCA')                |     0.546 |          0.543 |  0.222 |                         0.153 |         0.004 |                     0 |
| ('credit-g', 'SPCA')               |     0.665 |          0.639 |  0.363 |                         0.175 |         7.84  |                     0 |
| ('credit-g', 'UMAP')               |     0.417 |          0.372 |  0.229 |                         0.56  |         3.846 |                     0 |
| ('wdbc', 'AE_shallow')             |     0.783 |          0.539 |  0.061 |                         0.585 |         4.311 |                     0 |
| ('wdbc', 'AE_std')                 |     0.767 |          0.548 |  0.073 |                         0.362 |        16.18  |                     0 |
| ('wdbc', 'PCA')                    |     0.76  |          0.758 |  0.168 |                         0.182 |         0.003 |                     0 |
| ('wdbc', 'SPCA')                   |     0.878 |          0.876 |  0.062 |                         0.411 |         3.481 |                     0 |
| ('wdbc', 'UMAP')                   |     0.811 |          0.312 |  0.049 |                         0.798 |         2.332 |                     0 |
| ('sonar', 'AE_shallow')            |     0.658 |          0.601 |  0.095 |                         0.464 |         2.285 |                     0 |
| ('sonar', 'AE_std')                |     0.65  |          0.583 |  0.108 |                         0.318 |         8.462 |                     0 |
| ('sonar', 'PCA')                   |     0.627 |          0.627 |  0.103 |                         0.109 |         0.004 |                     0 |
| ('sonar', 'SPCA')                  |     0.816 |          0.816 |  0.075 |                         0.372 |         2.215 |                     0 |
| ('sonar', 'UMAP')                  |     0.691 |          0.641 |  0.095 |                         0.773 |         1.839 |                     0 |
| ('spambase', 'AE_shallow')         |     0.415 |          0.361 |  0.155 |                         0.372 |        26.84  |                     0 |
| ('spambase', 'AE_std')             |     0.408 |          0.35  |  0.163 |                         0.319 |       131.297 |                     0 |
| ('spambase', 'PCA')                |     0.509 |          0.505 |  0.172 |                         0.678 |         0.011 |                     0 |
| ('spambase', 'SPCA')               |     0.636 |          0.636 |  0.201 |                         0.391 |         7.442 |                     0 |
| ('spambase', 'UMAP')               |     0.435 |          0.341 |  0.149 |                         0.535 |        10.211 |                     0 |
| ('kr-vs-kp', 'AE_shallow')         |     0.528 |          0.528 |  0.155 |                         0.392 |        17.928 |                     0 |
| ('kr-vs-kp', 'AE_std')             |     0.556 |          0.556 |  0.166 |                         0.247 |        89.156 |                     0 |
| ('kr-vs-kp', 'PCA')                |     0.638 |          0.638 |  0.224 |                         0.192 |         0.009 |                     0 |
| ('kr-vs-kp', 'SPCA')               |     0.719 |          0.719 |  0.273 |                         0.204 |        19.941 |                     0 |
| ('kr-vs-kp', 'UMAP')               |     0.436 |          0.436 |  0.219 |                         0.561 |        13.41  |                     0 |
| ('tic-tac-toe', 'AE_shallow')      |     0.645 |          0.61  |  0.266 |                         0.288 |         6.375 |                     0 |
| ('tic-tac-toe', 'AE_std')          |     0.665 |          0.641 |  0.308 |                         0.212 |        25.207 |                     0 |
| ('tic-tac-toe', 'PCA')             |     0.56  |          0.56  |  0.313 |                         0.089 |         0.002 |                     0 |
| ('tic-tac-toe', 'SPCA')            |     0.586 |          0.585 |  0.495 |                         0.117 |         0.704 |                     0 |
| ('tic-tac-toe', 'UMAP')            |     0.579 |          0.455 |  0.365 |                         0.661 |         3.193 |                     0 |
| ('qsar-biodeg', 'AE_shallow')      |     0.639 |          0.547 |  0.103 |                         0.34  |         7.931 |                     0 |
| ('qsar-biodeg', 'AE_std')          |     0.641 |          0.579 |  0.108 |                         0.241 |        30.628 |                     0 |
| ('qsar-biodeg', 'PCA')             |     0.725 |          0.715 |  0.079 |                         0.289 |         0.003 |                     0 |
| ('qsar-biodeg', 'SPCA')            |     0.84  |          0.838 |  0.171 |                         0.395 |         6.024 |                     0 |
| ('qsar-biodeg', 'UMAP')            |     0.57  |          0.497 |  0.144 |                         0.665 |         3.814 |                     0 |
| ('PhishingWebsites', 'AE_shallow') |     0.548 |          0.543 |  0.151 |                         0.27  |        62.346 |                     0 |
| ('PhishingWebsites', 'AE_std')     |     0.574 |          0.568 |  0.187 |                         0.214 |       304.161 |                     0 |
| ('PhishingWebsites', 'PCA')        |     0.605 |          0.605 |  0.307 |                         0.171 |         0.027 |                     0 |
| ('PhishingWebsites', 'SPCA')       |     0.703 |          0.699 |  0.392 |                         0.242 |        11.622 |                     0 |
| ('PhishingWebsites', 'UMAP')       |     0.35  |          0.349 |  0.269 |                         0.301 |        13.507 |                     0 |
| ('churn', 'AE_shallow')            |     0.629 |          0.608 |  0.478 |                         0.644 |        30.222 |                     0 |
| ('churn', 'AE_std')                |     0.624 |          0.582 |  0.465 |                         0.409 |       137.312 |                     0 |
| ('churn', 'PCA')                   |     0.712 |          0.712 |  0.536 |                         0.27  |         0.008 |                     0 |
| ('churn', 'SPCA')                  |     0.861 |          0.856 |  0.746 |                         0.208 |         2.277 |                     0 |
| ('churn', 'UMAP')                  |     0.568 |          0.539 |  0.611 |                         0.368 |        10.283 |                     0 |
| ('madelon', 'AE_shallow')          |     0.653 |          0.598 |  0.875 |                         0.163 |        23.587 |                     0 |
| ('madelon', 'AE_std')              |     0.696 |          0.643 |  0.873 |                         0.214 |       132.558 |                     0 |
| ('madelon', 'PCA')                 |     0.736 |          0.736 |  0.879 |                         0.013 |         0.086 |                     0 |
| ('madelon', 'SPCA')                |     0.88  |          0.876 |  0.927 |                         0.127 |        49.842 |                     0 |
| ('madelon', 'UMAP')                |     0.55  |          0.501 |  0.912 |                         0.258 |        13.417 |                     0 |
| ('ozone-level-8hr', 'AE_shallow')  |     0.739 |          0.662 |  0.065 |                         0.447 |        18.034 |                     0 |
| ('ozone-level-8hr', 'AE_std')      |     0.715 |          0.611 |  0.088 |                         0.379 |        71.355 |                     0 |
| ('ozone-level-8hr', 'PCA')         |     0.694 |          0.694 |  0.17  |                         0.047 |         0.006 |                     0 |
| ('ozone-level-8hr', 'SPCA')        |     0.894 |          0.894 |  0.109 |                         0.352 |        10.341 |                     0 |
| ('ozone-level-8hr', 'UMAP')        |     0.808 |          0.642 |  0.06  |                         0.859 |        10.622 |                     0 |
| ('hill-valley', 'AE_shallow')      |     0.89  |          0.054 |  0.012 |                         0.991 |         8.362 |                     0 |
| ('hill-valley', 'AE_std')          |     0.704 |          0.025 |  0.022 |                         0.989 |        39.448 |                     0 |
| ('hill-valley', 'PCA')             |     0.265 |          0.202 |  0.485 |                         0.25  |         0.007 |                     0 |
| ('hill-valley', 'SPCA')            |     1     |          1     |  0     |                         0.999 |         5.105 |                     0 |
| ('hill-valley', 'UMAP')            |     0.276 |          0.228 |  0.342 |                         0.279 |         4.478 |                     0 |
| ('musk', 'AE_shallow')             |     0.688 |          0.634 |  0.105 |                         0.43  |        38.702 |                     0 |
| ('musk', 'AE_std')                 |     0.68  |          0.61  |  0.117 |                         0.339 |       209.971 |                     0 |
| ('musk', 'PCA')                    |     0.752 |          0.75  |  0.219 |                         0.234 |         0.044 |                     0 |
| ('musk', 'SPCA')                   |     0.833 |          0.832 |  0.183 |                         0.339 |        55.032 |                     0 |
| ('musk', 'UMAP')                   |     0.558 |          0.532 |  0.144 |                         0.449 |        12.951 |                     0 |
| ('gina_agnostic', 'AE_shallow')    |     0.476 |          0.397 |  0.24  |                         0.204 |        38.384 |                     0 |
| ('gina_agnostic', 'AE_std')        |     0.471 |          0.445 |  0.265 |                         0.22  |       264.737 |                     0 |
| ('gina_agnostic', 'PCA')           |     0.563 |          0.563 |  0.31  |                         0.029 |         0.255 |                     0 |
| ('gina_agnostic', 'SPCA')          |     0.667 |          0.666 |  0.58  |                         0.06  |       138.567 |                     0 |
| ('gina_agnostic', 'UMAP')          |     0.412 |          0.368 |  0.256 |                         0.496 |        20.445 |                     0 |
| ('Bioresponse', 'AE_shallow')      |     0.624 |          0.577 |  0.233 |                         0.504 |        60.475 |                     0 |
| ('Bioresponse', 'AE_std')          |     0.605 |          0.553 |  0.246 |                         0.323 |       475.889 |                     0 |
| ('Bioresponse', 'PCA')             |     0.709 |          0.684 |  0.199 |                         0.62  |         0.95  |                     0 |
| ('Bioresponse', 'SPCA')            |     0.69  |          0.653 |  0.267 |                         0.339 |       401.492 |                     0 |
| ('Bioresponse', 'UMAP')            |     0.617 |          0.554 |  0.322 |                         0.54  |        27.587 |                     0 |
| ('clean1', 'AE_shallow')           |     0.688 |          0.641 |  0.102 |                         0.432 |         4.29  |                     0 |
| ('clean1', 'AE_std')               |     0.69  |          0.618 |  0.108 |                         0.333 |        16.26  |                     0 |
| ('clean1', 'PCA')                  |     0.752 |          0.75  |  0.182 |                         0.133 |         0.011 |                     0 |
| ('clean1', 'SPCA')                 |     0.848 |          0.845 |  0.175 |                         0.337 |        11.543 |                     0 |
| ('clean1', 'UMAP')                 |     0.685 |          0.631 |  0.101 |                         0.767 |         2.196 |                     0 |

## 7. Per dataset: max WRAcc, mean over k and seeds

### Best-First Search

| dataset          |   inputs |   AE_shallow |   AE_std |   PCA |   SPCA |   UMAP |   no reduction | best   |
|:-----------------|---------:|-------------:|---------:|------:|-------:|-------:|---------------:|:-------|
| Ionosphere       |       34 |        0.054 |    0.058 | 0.06  |  0.056 |  0.058 |          0.069 | PCA    |
| Soybean          |       97 |        0.087 |    0.078 | 0.069 |  0.088 |  0.09  |          0.241 | UMAP   |
| Arrhythmia       |      331 |        0.054 |    0.054 | 0.059 |  0.057 |  0.032 |          0.066 | PCA    |
| Mushroom         |      117 |        0.092 |    0.087 | 0.103 |  0.104 |  0.063 |          0.182 | SPCA   |
| Adult            |      108 |        0.05  |    0.047 | 0.072 |  0.055 |  0.014 |          0.095 | PCA    |
| Indoor           |      564 |        0.1   |    0.089 | 0.107 |  0.105 |  0.074 |          0.107 | PCA    |
| credit-g         |       61 |        0.031 |    0.03  | 0.043 |  0.034 |  0.031 |          0.055 | PCA    |
| wdbc             |       30 |        0.122 |    0.117 | 0.12  |  0.125 |  0.125 |          0.127 | SPCA   |
| sonar            |       60 |        0.064 |    0.062 | 0.055 |  0.072 |  0.075 |          0.081 | UMAP   |
| spambase         |       57 |        0.086 |    0.086 | 0.106 |  0.103 |  0.096 |          0.117 | PCA    |
| kr-vs-kp         |       73 |        0.042 |    0.049 | 0.041 |  0.048 |  0.042 |          0.134 | AE_std |
| tic-tac-toe      |       27 |        0.033 |    0.033 | 0.044 |  0.043 |  0.025 |          0.077 | PCA    |
| qsar-biodeg      |       41 |        0.06  |    0.057 | 0.062 |  0.061 |  0.059 |          0.107 | PCA    |
| PhishingWebsites |       68 |        0.087 |    0.089 | 0.102 |  0.11  |  0.055 |          0.163 | SPCA   |
| churn            |       33 |        0.03  |    0.033 | 0.041 |  0.039 |  0.044 |          0.041 | UMAP   |
| madelon          |      500 |        0.024 |    0.026 | 0.032 |  0.028 |  0.015 |          0.035 | PCA    |
| ozone-level-8hr  |       72 |        0.024 |    0.024 | 0.019 |  0.023 |  0.024 |          0.025 | UMAP   |
| hill-valley      |      100 |        0.015 |    0.013 | 0.035 |  0.015 |  0.015 |          0.017 | PCA    |
| musk             |      166 |        0.039 |    0.032 | 0.029 |  0.031 |  0.051 |          0.055 | UMAP   |
| gina_agnostic    |      970 |        0.06  |    0.063 | 0.061 |  0.07  |  0.063 |          0.099 | SPCA   |
| Bioresponse      |     1776 |        0.031 |    0.029 | 0.029 |  0.033 |  0.031 |          0.12  | SPCA   |
| clean1           |      168 |        0.048 |    0.045 | 0.047 |  0.052 |  0.06  |          0.115 | UMAP   |

### Beam Search

| dataset          |   inputs |   AE_shallow |   AE_std |   PCA |   SPCA |   UMAP |   no reduction | best       |
|:-----------------|---------:|-------------:|---------:|------:|-------:|-------:|---------------:|:-----------|
| Ionosphere       |       34 |        0.132 |    0.145 | 0.148 |  0.134 |  0.117 |          0.181 | PCA        |
| Soybean          |       97 |        0.217 |    0.203 | 0.222 |  0.215 |  0.195 |          0.25  | PCA        |
| Arrhythmia       |      331 |        0.058 |    0.056 | 0.069 |  0.066 |  0.053 |          0.087 | PCA        |
| Mushroom         |      117 |        0.193 |    0.169 | 0.196 |  0.192 |  0.111 |          0.234 | PCA        |
| Adult            |      108 |        0.082 |    0.08  | 0.101 |  0.097 |  0.02  |          0.099 | PCA        |
| Indoor           |      564 |        0.225 |    0.204 | 0.229 |  0.227 |  0.131 |        nan     | PCA        |
| credit-g         |       61 |        0.049 |    0.053 | 0.069 |  0.064 |  0.057 |          0.079 | PCA        |
| wdbc             |       30 |        0.197 |    0.186 | 0.192 |  0.185 |  0.212 |          0.201 | UMAP       |
| sonar            |       60 |        0.123 |    0.116 | 0.145 |  0.121 |  0.119 |          0.138 | PCA        |
| spambase         |       57 |        0.156 |    0.143 | 0.17  |  0.153 |  0.158 |          0.165 | PCA        |
| kr-vs-kp         |       73 |        0.058 |    0.068 | 0.074 |  0.075 |  0.064 |          0.134 | SPCA       |
| tic-tac-toe      |       27 |        0.061 |    0.058 | 0.078 |  0.079 |  0.043 |          0.077 | SPCA       |
| qsar-biodeg      |       41 |        0.12  |    0.117 | 0.116 |  0.126 |  0.113 |          0.137 | SPCA       |
| PhishingWebsites |       68 |        0.141 |    0.156 | 0.172 |  0.191 |  0.113 |          0.194 | SPCA       |
| churn            |       33 |        0.039 |    0.039 | 0.043 |  0.041 |  0.048 |          0.041 | UMAP       |
| madelon          |      500 |        0.044 |    0.045 | 0.052 |  0.057 |  0.033 |        nan     | SPCA       |
| ozone-level-8hr  |       72 |        0.032 |    0.032 | 0.031 |  0.032 |  0.029 |          0.035 | AE_shallow |
| hill-valley      |      100 |        0.023 |    0.023 | 0.06  |  0.019 |  0.024 |          0.021 | PCA        |
| musk             |      166 |        0.063 |    0.061 | 0.043 |  0.047 |  0.069 |          0.078 | UMAP       |
| gina_agnostic    |      970 |        0.095 |    0.1   | 0.084 |  0.101 |  0.08  |        nan     | SPCA       |
| Bioresponse      |     1776 |        0.06  |    0.057 | 0.048 |  0.05  |  0.067 |        nan     | UMAP       |
| clean1           |      168 |        0.098 |    0.102 | 0.093 |  0.087 |  0.104 |          0.229 | UMAP       |

## 8. Per dataset: DBI of the subgroups, mean over k and seeds (lower is better)

### Best-First Search

| dataset          |   AE_shallow |   AE_std |   PCA |   SPCA |   UMAP | best       |
|:-----------------|-------------:|---------:|------:|-------:|-------:|:-----------|
| Ionosphere       |         7.58 |     7.81 |  7.59 |   8.6  |  10.48 | AE_shallow |
| Soybean          |         6.33 |     7.11 |  6.2  |   7.41 |   8.22 | PCA        |
| Arrhythmia       |         6.27 |     6.52 |  6.9  |   8.14 |   6.64 | AE_shallow |
| Mushroom         |         7.35 |     9.1  |  8.88 |  10.07 |   5.75 | UMAP       |
| Adult            |         7.29 |     9.67 |  8.23 |   9.53 |   7.49 | AE_shallow |
| Indoor           |         7.43 |     9.39 |  8.92 |  10.08 |   6.19 | UMAP       |
| credit-g         |         7.45 |     8.91 |  8.35 |   9.8  |   6.76 | UMAP       |
| wdbc             |         8.32 |     8.62 |  7.85 |   9.93 |  11.37 | PCA        |
| sonar            |         6.55 |     6.57 |  6.33 |   6.92 |   6.95 | PCA        |
| spambase         |         8.23 |     9.52 |  9.93 |  10.42 |   7.21 | UMAP       |
| kr-vs-kp         |         6.73 |     8.62 |  8.04 |   9.04 |   6.91 | AE_shallow |
| tic-tac-toe      |         8.46 |     9.21 | 14.3  |  14.69 |   7.18 | UMAP       |
| qsar-biodeg      |         8.32 |     9.17 |  9.39 |   8.76 |   7.85 | UMAP       |
| PhishingWebsites |         8.68 |     9.97 | 10.52 |   9.54 |   7.68 | UMAP       |
| churn            |         6.66 |     8.49 | 12.69 |  23.46 |   9.04 | AE_shallow |
| madelon          |        11.44 |    11.02 | 11.86 |  11.38 |  11.52 | AE_std     |
| ozone-level-8hr  |         9.68 |     9.66 | 11.63 |  10.25 |   7.91 | UMAP       |
| hill-valley      |       384.58 |  2396.82 |  6.34 | 515.43 |   8.16 | PCA        |
| musk             |         7.63 |     9.47 |  8.15 |   8.13 |   6.64 | UMAP       |
| gina_agnostic    |        10.31 |    11.31 | 10.44 |   9.95 |   7.22 | UMAP       |
| Bioresponse      |         7.66 |     9.37 |  7.51 |  10.62 |   7.29 | UMAP       |
| clean1           |         7.01 |     7.75 |  6.86 |   6.99 |   8.25 | PCA        |

### Beam Search

| dataset          |   AE_shallow |    AE_std |      PCA |     SPCA |     UMAP | best       |
|:-----------------|-------------:|----------:|---------:|---------:|---------:|:-----------|
| Ionosphere       |        75.82 |     83.8  |    82.67 |    84.56 |   181.55 | AE_shallow |
| Soybean          |        65.8  |     66.46 |    66.45 |    77.22 |   158.37 | AE_shallow |
| Arrhythmia       |        59.59 |     55.08 |    76.37 |    60.25 |    44.91 | UMAP       |
| Mushroom         |       193.82 |    177.86 |   121.87 |   364.29 |   215.78 | PCA        |
| Adult            |       384.02 |    298.2  |   692.95 |   300.24 |   300.73 | AE_std     |
| Indoor           |       145.8  |    259.36 |   338.63 |   305.03 |  3018.31 | AE_shallow |
| credit-g         |       127.14 |    165.9  |   165.95 |   179.88 |   114.06 | UMAP       |
| wdbc             |        85.73 |     96.98 |   103.88 |    80.97 |   158.03 | SPCA       |
| sonar            |        56.07 |     67.49 |    54.43 |    53.6  |    62.09 | SPCA       |
| spambase         |       259.34 |    187.68 |   125.04 |   132.68 |   158.99 | PCA        |
| kr-vs-kp         |       129.94 |    173.8  |   119.67 |   145.48 |   115.09 | UMAP       |
| tic-tac-toe      |       135.66 |    189.79 |   122.83 |   163.81 |    88.52 | UMAP       |
| qsar-biodeg      |       105.78 |    178.56 |    95.4  |   189.04 |    87.76 | UMAP       |
| PhishingWebsites |       205.44 |    281.68 |   334.31 |   242.34 |   208.4  | AE_shallow |
| churn            |       152.93 |    156.62 |   190.05 |   307.46 |   732.67 | AE_shallow |
| madelon          |       234.38 |    247.87 |   364.37 |   237.32 |   204.17 | UMAP       |
| ozone-level-8hr  |        91.68 |    116.7  |   191.83 |   146.12 |   137.38 | AE_shallow |
| hill-valley      |    281008    | 215663    | 17530.2  | 42046.4  |  2037.21 | UMAP       |
| musk             |       162.8  |    257.67 |   252.55 |   217.25 | 59475.8  | AE_shallow |
| gina_agnostic    |       264.76 |    352.66 |   144.32 |   447.83 |   157.03 | PCA        |
| Bioresponse      |       175.56 |    211.72 |   165.91 |   272.39 |   134.6  | UMAP       |
| clean1           |        76.03 |    110.44 |   109.19 |    82    |   159.25 | AE_shallow |

## 9. Reproduction of Van der Haar et al. (IDA 2022), Best-First Search

Their number of components and scaling. Max WRAcc: as reported, in our runs (5 seeds), with PCA at the same k.

| dataset | k | reported | our runs: min - max | PCA | no reduction |
|---|---|---|---|---|---|
| Ionosphere | 5 | 0.089 | 0.049 - 0.069 (n=5) | 0.060 | 0.069 |
| Soybean | 9 | 0.115 | 0.076 - 0.100 (n=5) | 0.072 | 0.241 |
| Adult | 7 | 0.053 | 0.049 - 0.064 (n=5) | 0.072 | 0.095 |
| Mushroom | 5 | 0.113 | 0.042 - 0.077 (n=5) | 0.103 | 0.182 |
| Arrhythmia | 8 | 0.058 | 0.049 - 0.060 (n=5) | 0.060 | 0.066 |
| Indoor | 9 | 0.109 | 0.093 - 0.107 (n=5) | 0.107 | 0.107 |

## 10. SparsePCA with fewer input columns per component

SPCA_c10 and SPCA_c5: the penalty is raised per dataset until a component uses at most 10 or 5 input columns on average. Max WRAcc is the mean over k and both searches; W/T/L counts datasets where the method in the row is better.

| method | datasets | columns per component, median (min - max) | max WRAcc relative to SPCA, median | W/T/L vs SPCA | W/T/L vs PCA (p) | W/T/L vs AE_std (p) |
|---|---|---|---|---|---|---|
| SPCA | 22 | not stored | 100% | 0/22/0 | 10/0/12 (0.799) | 16/0/6 (0.002) |
| SPCA_c10 | 22 | 8.0 (2.6 - 9.6) | 96% | 7/0/15 | 8/0/14 (0.063) | 11/0/11 (1.000) |
| SPCA_c5 | 22 | 3.5 (1.2 - 9.6) | 95% | 5/0/17 | 6/0/16 (0.033) | 10/0/12 (0.545) |

