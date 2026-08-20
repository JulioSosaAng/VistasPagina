import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# 1. Importar los datos y establecer la columna 'date' como índice, parseándola como fecha
df = pd.read_csv('fcc-forum-pageviews.csv', index_col='date', parse_dates=True)

# 2. Limpiar los datos: filtrar el 2.5% inferior y el 2.5% superior (valores atípicos extremos)
df = df[(df['value'] >= df['value'].quantile(0.025)) & (df['value'] <= df['value'].quantile(0.975))]


# 3. Función para el Gráfico de Línea
def draw_line_plot():
    # Usar una copia de los datos
    df_line = df.copy()
    
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(df_line.index, df_line['value'], color='red')
    
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')
    
    fig.savefig('line_plot.png')
    return fig


# 4. Función para el Gráfico de Barras
def draw_bar_plot():
    # Usar una copia de los datos
    df_bar = df.copy()
    
    # Extraer el año y el nombre completo del mes del índice de fecha
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month_name()
    
    # Agrupar por año y mes, y calcular el promedio de vistas
    df_bar_grouped = df_bar.groupby(['year', 'month'])['value'].mean().unstack()
    
    # Ordenar las columnas (meses) cronológicamente para que no queden alfabéticamente desordenadas
    month_order = ['January', 'February', 'March', 'April', 'May', 'June', 
                   'July', 'August', 'September', 'October', 'November', 'December']
    df_bar_grouped = df_bar_grouped.reindex(columns=month_order)
    
    fig, ax = plt.subplots(figsize=(10, 6))
    df_bar_grouped.plot(kind='bar', ax=ax)
    
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title='Months')
    
    fig.savefig('bar_plot.png')
    return fig


# 5. Función para los Diagramas de Caja (Box Plot)
def draw_box_plot():
    # Usar una copia de los datos y reiniciar el índice para poder acceder a 'date' como columna
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    
    # Extraer el año y la abreviatura del mes (Jan, Feb, Mar, etc.)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]
    
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    # Gráfico de caja por Año (Tendencia)
    sns.boxplot(x='year', y='value', data=df_box, ax=axes[0])
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')
    
    # Gráfico de caja por Mes (Estacionalidad)
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    sns.boxplot(x='month', y='value', data=df_box, ax=axes[1], order=month_order)
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')
    
    fig.savefig('box_plot.png')
    return fig
