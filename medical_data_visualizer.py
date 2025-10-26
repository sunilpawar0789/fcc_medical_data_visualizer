import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("https://raw.githubusercontent.com/freeCodeCamp/boilerplate-medical-data-visualizer/main/medical_examination.csv")

#Add column
bmi = df['weight'] / ((df['height']/100)**2)
df['overweight'] = (bmi > 25).astype(int)

df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
df['gluc'] =(df['gluc'] > 1).astype(int)

def draw_cat_plot():
    #Melt
    df_cat = pd.melt(
        df,
        id_vars=['cardio'],
        value_vars=['cholesterol','gluc','smoke','alco','active','overweight']
    )

    #Group and reformat
    df_cat = df_cat.groupby(['cardio','variable','value']).size().reset_index(name='total')

    g = sns.catplot(
        data=df_cat, kind='bar',x='variable',y='total', hue='value', col='cardio'
    )

    fig = g.fig
    fig.tight_layout()
    return fig

def draw_heat_map():
    df_heat =  df[df['ap_lo'] <= df['ap_hi']]
    df_heat = df_heat[
        (df_heat['height'] >= df_heat['height'].quantile(0.025))&
        (df_heat['height'] <= df_heat['height'].quantile(0.975))&
        (df_heat['weight'] >= df_heat['weight'].quantile(0.025))&
        (df_heat['weight'] <= df_heat['weight'].quantile(0.975))
    ]    

    corr = df_heat.corr()
    
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # Plot heatmap
    fig, ax = plt.subplots(figsize=(12, 10))
    sns.heatmap(
        corr, mask=mask, annot=True, fmt='.1f', center=0,
        square=True, linewidths=.5, cbar_kws={'shrink': .5}, ax=ax
    )
    fig.tight_layout()
    return fig
#print(df.head())