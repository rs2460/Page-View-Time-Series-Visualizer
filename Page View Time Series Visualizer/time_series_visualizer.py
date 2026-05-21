import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# ── 1. Import data ────────────────────────────────────────────────────────────
df = pd.read_csv(
    'fcc-forum-pageviews.csv',
    index_col='date',
    parse_dates=True
)

# ── 2. Clean: remove top 2.5 % and bottom 2.5 % ──────────────────────────────
df = df[
    (df['value'] >= df['value'].quantile(0.025)) &
    (df['value'] <= df['value'].quantile(0.975))
]


# ── 3. Line chart ─────────────────────────────────────────────────────────────
def draw_line_plot():
    fig, ax = plt.subplots(figsize=(32, 10))

    ax.plot(df.index, df['value'], color='red', linewidth=1)

    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    fig.savefig('line_plot.png')
    return fig


# ── 4. Bar chart ──────────────────────────────────────────────────────────────
def draw_bar_plot():
    df_bar = df.copy()
    df_bar['year']  = df_bar.index.year
    df_bar['month'] = df_bar.index.month

    # Average page views per year-month combination
    df_bar = df_bar.groupby(['year', 'month'])['value'].mean().unstack()

    # Rename columns to full month names
    month_names = [
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ]
    df_bar.columns = month_names

    fig, ax = plt.subplots(figsize=(15, 8))

    df_bar.plot(kind='bar', ax=ax)

    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title='Months', labels=month_names)
    ax.set_xticklabels([str(y) for y in df_bar.index], rotation=90)

    fig.savefig('bar_plot.png')
    return fig


# ── 5. Box plots ──────────────────────────────────────────────────────────────
def draw_box_plot():
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year']       = df_box['date'].dt.year
    df_box['month']      = df_box['date'].dt.strftime('%b')   # 'Jan', 'Feb', …
    df_box['month_num']  = df_box['date'].dt.month            # for sort order

    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(28, 10))

    # Year-wise box plot
    sns.boxplot(data=df_box, x='year', y='value', ax=ax1)
    ax1.set_title('Year-wise Box Plot (Trend)')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Page Views')
    ax1.yaxis.set_major_locator(ticker.MultipleLocator(20000))

    # Month-wise box plot
    sns.boxplot(data=df_box, x='month', y='value', order=month_order, ax=ax2)
    ax2.set_title('Month-wise Box Plot (Seasonality)')
    ax2.set_xlabel('Month')
    ax2.set_ylabel('Page Views')

    fig.savefig('box_plot.png')
    return fig
