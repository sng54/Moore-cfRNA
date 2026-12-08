# BME 6120 Moore et al. cfRNA project

## Submission notebook and reproduction

The submission notebook is [`moore_cfRNA_final.ipynb`](moore_cfRNA_final.ipynb).
[`moore_figure3_step1.ipynb`](moore_figure3_step1.ipynb) remains the working notebook.
The final notebook reproduces the raw-count QC, Figure 2b normalization, CEDAR 29-gene
discovery, Figures 3a and 3b, and the liver-enriched BCC score extension.

### Reproduce from a fresh Codespace

1. Create a Codespace from this repository and open `moore_cfRNA_final.ipynb`.
   The Codespace installs the pinned Python dependencies in [`requirements.txt`](requirements.txt).
   If running outside the configured dev container, install them with:

   ```bash
   python -m pip install -r requirements.txt
   ```

2. Install R and the R packages required by the authors' normalization, discovery, and
   deconvolution scripts:

   ```bash
   sudo apt-get update
   sudo apt-get install -y r-base
   Rscript -e 'install.packages("BiocManager", repos="https://cloud.r-project.org"); BiocManager::install("edgeR", ask=FALSE, update=FALSE); install.packages("e1071", repos="https://cloud.r-project.org")'
   ```

3. In VS Code, select the Python 3.12 notebook kernel and run the notebook from the top.
   The initial setup cell checks for `BiocManager`, `edgeR`, and `e1071` and downloads
   the HPA v22 `Tissue_RNA_Atlas.csv.gz` file if it is missing.

The notebook fetches `pdac_genecount.csv.gz`, `pdac_meta.csv`, `updated_intrinsic.csv`,
and the authors' R scripts from
[`ohsu-cedar-comp-hub/2024_ngolab_cfRNA`](https://github.com/ohsu-cedar-comp-hub/2024_ngolab_cfRNA)
at pinned revision `ea83463`. No GSE245535 biopsy data are used in the final submission.
Generated figures and the complete 131-gene table are saved under `results/`.

## Original assignment and repository documentation

Template repository for the BME 6120 Project 4 agentic AI session.

**Homework assignment (due Dec 8, 2026):** [docs/homework-before-session-2.md](docs/homework-before-session-2.md)

Opening a GitHub Codespace from this repo builds the dev container defined in
[`.devcontainer/devcontainer.json`](.devcontainer/devcontainer.json), so every student gets the
same environment:

- Python 3.12, with numpy, pandas, scipy, matplotlib, seaborn, statsmodels, scikit-learn and
  ipykernel (versions pinned in [`requirements.txt`](requirements.txt))
- Node.js
- Claude Code (`claude`)
- GitHub Copilot CLI (`copilot`)
- OpenAI Codex CLI (`codex`)
- Google Antigravity CLI (`agy`)

## Open a codespace

Click **Use this template → Create a new repository** to make your own copy. Then, in your copy,
click **Code → Codespaces → Create codespace on main**. Do not open a codespace on this repository
itself: you cannot push to it.

## Status

The Python environment is defined by `requirements.txt`; the R dependencies for the Moore
reproduction are installed separately using the commands above.
