# Shap-E-Colab

The goal of this repository is to provide a Colab notebook to run ["OpenAI's Shape-E"][shap-e-github] model.

## What is Shap-E?

[Shap-E][shap-e-paper] is a conditional generative model that produces 3D implicit functions (NeRF-style neural fields) from text prompts or images. Unlike earlier 3D diffusion models, it generates implicit representations directly, which makes sampling significantly faster.

## Usage

-   Run [`sample_to_3d_ipynb.ipynb`][shap-e-notebook].
[![Open In Colab][colab-badge]][shap-e-notebook]

The notebook lets you:

-   Generate 3D objects conditioned on a **text prompt** or an **image prompt** without overwriting the other result.
-   Tune `guidance scale`, `batch size`, `render size`, and `seed` with interactive controls.
-   Render animated turntable GIFs of the selected result, with a side-by-side comparison of the `nerf` and `stf` rendering modes.
-   Export generated meshes as `.ply` and `.glb` files, locally by default or optionally to Google Drive.

A CUDA GPU is recommended. The notebook falls back to CPU when CUDA is unavailable, but generation is substantially slower. Shap-E and the additional Python packages are pinned in the installation cell.

### Sample prompts

Try replacing the default prompt with, for example:

-   `a shark`
-   `a corgi`
-   `a vintage red bicycle`
-   `a ceramic vase with blue flowers`

## Outputs

Each export creates a timestamped directory under `shap-e-outputs` in the current working directory. Set `use_google_drive = True` in the export cell to use `MyDrive/shap-e-outputs/` instead.

Every run directory contains the generated `.ply` and `.glb` meshes and a `metadata.json` file recording the prompt or image URL, sampling and rendering settings, seed, device, Shap-E commit, and package versions. Existing runs are not overwritten.

## Notebook validation

Run the lightweight validation check with:

```bash
python scripts/validate_notebook.py sample_to_3d_ipynb.ipynb
```

The check validates the notebook structure and compiles its Python cells after removing IPython magic and shell lines. It does not execute the notebook, download models, or run generation. GitHub Actions runs the same check for pull requests and pushes to `main`.

## References

[1] Jun, Heewoo & Nichol, Alex. [*Shap-E: Generating Conditional 3D Implicit Functions*][shap-e-paper]. arXiv 2023.

[shap-e-github]: <https://github.com/openai/shap-e>
[shap-e-paper]: <https://arxiv.org/abs/2305.02463>
[shap-e-notebook]: <https://colab.research.google.com/github/woctezuma/shap-e-colab/blob/main/sample_to_3d_ipynb.ipynb>
[colab-badge]: <https://colab.research.google.com/assets/colab-badge.svg>
