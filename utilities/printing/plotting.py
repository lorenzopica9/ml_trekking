import seaborn as sns
from scipy.stats import pearsonr
import matplotlib.pyplot as plt
import os

def plot_exploration_grid(df, features, out_dir_fig='./output/figs/'):

    # get pearson coefficient for each cell above the diagonal
    def corr_annot(x, y, **kwargs):
        # coefficient and p-value
        r, p = pearsonr(x, y)
        ax = plt.gca()
        ax.annotate(f'r = {r:.2f}', xy=(0.5, 0.5), xycoords='axes fraction',
                    ha='center', va='center', fontsize=12)
        ax.set_axis_off()

    # create empty grid
    g = sns.PairGrid(df[features], diag_sharey=False)

    # map_diag apllies specified instruction to diagonal cells
    g.map_diag(sns.histplot, kde=True)

    # map_lower applies specified instruction to below diagonal cells
    g.map_lower(sns.scatterplot, s=15, alpha=0.6)   # s = dimensione punti, alpha = trasparenza

    # map_upper applies specified instruction to above diagonal cells
    g.map_upper(corr_annot)

    g.fig.suptitle("Variables preliminary exploration", y=1.02)

    os.makedirs(out_dir_fig, exist_ok=True)
    g.savefig(out_dir_fig + 'exploration_grid.png', dpi=200)
