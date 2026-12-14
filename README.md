# 3D Closed-Volume Geological Modeling in Python: The Agost Strike-Slip Fault Zone (SE Spain)

Three-dimensional (3D) geological modeling is essential for analyzing complex
subsurface architectures, yet commercial geomodeling suites carry high licensing
costs, whereas lightweight open-source Python approaches have largely
remained restricted to hollow 2.5D surfaces or strictly convex "balloon-like" hulls
unable to interlock tightly. Here, we introduce a cost-free, reproducible Python
workflow for generating watertight, non-convex 3D closed geological volumes
exported as standalone interactive HTML models. Combining monotonic X-
ordered cubic-spline fault traces (CubicSpline), clockwise-closed Shapely
polygons, linear Digital Elevation Model interpolation (interp_topo), and vertical
triangulated fault meshes (Mesh3d), each geological unit is constructed as a Basic
Volume BV = (Ptop, Pbase, Ftop, Fbase) sealed by 1:1 homologous lateral ribbons.
Applied to the Miocene Agost Strike-Slip Fault Zone (eastern Betic Cordillera, SE
Spain), the resulting browser-based model (Agost_Strike_Slip_Model.html)
seamlessly integrates the uplifted Maigmó and Ventós Mesozoic–Cenozoic
footwall blocks, the curvilinear Maigmó, Barranco Blanco, and Ventós faults, the
relatively downthrown Sarganella wedge compartmentalized into en echelon
slices, the sigmoidal Agost Basin pull-apart depression, and three squeezed
Triassic salt walls. This workflow provides an accessible, license-free template
for 3D structural visualization, field-map validation, and teaching, directly
transferable to other steep-faulted terrains and adaptable to future volumetric
calculations.

How to use

The data directory contains all the data needed to build the model. These data are saved in csv files that must be read during model building.

The code can be found in the repository, it can be downloaded as ZIP by clicking in the green Code button. There are two Jupyter notebooks in which the process is fully described. The order in which these notebooks should be read is as follows:

- GM_data_treatment.ipynb
- General_model.ipynb

The figures directory contains png image files with the geological maps and a html file with the 3d model. Note that the html files in this directory may be larger than GitHug supports, so to be viewed they must be downloaded and opened in a local web browser

Download the code

The code can be found in the repository, it can be downloaded as ZIP by clicking in the green Code button. 

To reduce the code in the notebooks we have created the files: functions.py, colores.py and  GM_data.py that can be found in this repository

How to run the notebook

You can run the notebooks in Jupyter-Notebook or Visual Studio Code, you also need a Python kernel installed in your computer with all the libraries and packages installed.

To successfully run the notebook, you need to locate it in the same folder as the data directory and the files .py. In order to do this, you may just extract the ZIP file with the whole repository. 
You're now ready to go!

Authors:

Manuel Bullejos, Manuel Martín-Martín.

This research was funded by the Spanish Ministry of Science and Innovation (Research Project PID2025-167899NB-I00), 
Research Groups and Projects of the Generalitat Valenciana from the University of Alicante (CTMA-IGA), and 
Research Group FQM-343 of the Junta de Andalucía.
