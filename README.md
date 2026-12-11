# Shap-E-Colab

The goal of this repository is to provide a Colab notebook to run ["OpenAI's Shape-E"][shap-e-github] model.

## What is Shap-E?

[Shap-E][shap-e-paper] is a conditional generative model that produces 3D implicit functions (NeRF-style neural fields) from text prompts or images. Unlike earlier 3D diffusion models, it generates implicit representations directly, which makes sampling significantly faster.

## Usage

-   Run [`sample_to_3d_ipynb.ipynb`][shap-e-notebook].
[![Open In Colab][colab-badge]][shap-e-notebook]

The notebook lets you:

-   Generate 3D objects conditioned on a **text prompt** or an **image prompt**.
-   Tune `guidance scale`, `batch size`, and `render size` with interactive sliders.
-   Render animated turntable GIFs of the results, with a side-by-side comparison of the `nerf` and `stf` rendering modes.
-   Export the generated meshes as `.ply` and `.glb` files to `MyDrive/shap-e-outputs/` in your Google Drive.

### Sample prompts

Try replacing the default prompt with, for example:

-   `a shark`
-   `a corgi`
-   `a vintage red bicycle`
-   `a ceramic vase with blue flowers`

## Outputs

After running the notebook, you will see inline animated renders of each sample. The extracted meshes are saved to Google Drive, so they persist after the Colab session ends, and can be viewed in any 3D viewer that supports `.ply` or `.glb` (GLB works in web and AR viewers).

# References

[1] Jun, Heewoo & Nichol, Alex. [*Shap-E: Generating Conditional 3D Implicit Functions*][shap-e-paper]. arXiv 2023.

[shap-e-github]: <https://github.com/openai/shap-e>
[shap-e-paper]: <https://arxiv.org/abs/2305.02463>
[shap-e-notebook]: <https://colab.research.google.com/github/woctezuma/shap-e-colab/blob/main/sample_to_3d_ipynb.ipynb>
[colab-badge]: <https://colab.research.google.com/assets/colab-badge.svg>
