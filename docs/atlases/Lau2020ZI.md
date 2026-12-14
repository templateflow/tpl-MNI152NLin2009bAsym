# Lau et al. (2020) Human Zona Incerta Atlas

The Lau et al. (2020) Zona Incerta Atlas maps the human zona incerta (ZI), its rostral and caudal
subdivisions, the subthalamic nucleus, the red nucleus, Forel's fields, and adjacent white-matter
tracts at 0.5 mm isotropic resolution in `MNI152NLin2009bAsym` space (`SNSX32NLin2020Asym`
registered to `MNI152NLin2009bAsym`; OSF `https://osf.io/c8p5n/`).

## Methods

Thirty-two healthy adult participants underwent 7T MP2RAGE (T1map, R1map) and T2-weighted MRI at
Western University (`SNSX32NLin2020Asym`, 0.5 mm). Expert raters manually segmented 12 bilateral
structures per hemisphere, and Yiming Xiao nonlinearly registered the study template and masks to
`MNI152NLin2009bAsym` using FSL `flirt` and ANTs SyN (`SNSX32NLin2020Asym_space-MNI152NLin2009bAsym`).
Because composite regions (`ZIR`, `ZI`, `hfields`) and neighboring tracts overlap in voxel space,
the atlas is stored losslessly as per-hemisphere binary masks (`uint8`) and probability maps
(`probseg` in `[0, 1]`, stored as scaled `int16` with max precision error `1.53e-5`).

### Structures (12 per Hemisphere, `hemi-L` and `hemi-R`)

- `ZI`: Zona incerta (composite of `rZI` and `cZI`)
- `rZI`: Rostral zona incerta
- `cZI`: Caudal zona incerta
- `ZIR`: Zona incerta region (composite covering `ZI` and Forel's fields)
- `STN`: Subthalamic nucleus
- `RN`: Red nucleus
- `hfields`: Fields of Forel composite (`hf`, `fl`, `ft`)
- `hf`: Field H of Forel (prerubral field)
- `fl`: Fasciculus lenticularis (Field H2 of Forel)
- `ft`: Fasciculus thalamicus (Field H1 of Forel)
- `fct`: Fasciculus cerebellothalamicus
- `ml`: Medial lemniscus

## Files

- `tpl-MNI152NLin2009bAsym_hemi-{L,R}_atlas-Lau2020ZI_res-1_desc-<struct>_mask.nii.gz`: 24 binary
  consensus masks (`uint8`, unscaled, 0.5 mm).
- `tpl-MNI152NLin2009bAsym_hemi-{L,R}_atlas-Lau2020ZI_res-1_label-<struct>_probseg.nii.gz`: 24
  probabilistic maps (`[0, 1]`, scaled `int16`, 0.5 mm).

## License

Data released under the Creative Commons Attribution 4.0 International License (`CC-BY-4.0`,
verified on OSF `https://osf.io/c8p5n/`).

## References

- Lau JC, Xiao Y, Haast RAM, Gilmore G, Uludag K, MacDougall KW, Menon RS, Parrent AG, Peters TM,
  Khan AR (2020). Direct visualization and characterization of the human zona incerta and
  surrounding structures. Hum Brain Mapp 41(16):4500-4517. https://doi.org/10.1002/hbm.25137
- Lau JC, Xiao Y, Khan AR (2020). Human zona incerta atlas (SNSX32NLin2020Asym) [Data set]. OSF.
  https://osf.io/c8p5n/
