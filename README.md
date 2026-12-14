# ICBM 152 Nonlinear Asymmetric template, version 2009b

An unbiased average of the T1-weighted, T2-weighted and PD-weighted MRI scans of 152 young adults
from the International Consortium for Brain Mapping (ICBM), built at the Montreal Neurological
Institute (MNI) by Fonov et al. (2009, 2011), sampled at 0.5 mm.
It is one of six ICBM 2009 nonlinear templates that the MNI distributes
(https://nist.mni.mcgill.ca/icbm-152-nonlinear-atlases-2009/), and with its symmetric sister the
only one at 0.5 mm. The 2009b versions include only the T1w, T2w and PDw averages: no masks and no
tissue probability maps. All six describe the same anatomy and differ in sampling and
preprocessing; the MNI does not state which version of N3 corrected the 2009b scans.
This template is asymmetric: it keeps the average differences between the left and right
hemispheres. Fonov et al. (2011) recommend asymmetric templates as registration targets for
studies whose main goal is not to compare the two sides.

## Participants

152 healthy young adults (86 men, 66 women), aged 18 to 44 years (mean 25.0, SD 4.9),
scanned on a Philips 1.5 T Gyroscan at the MNI as part of the ICBM project
(Mazziotta et al., 1995). These are the subjects of the linear ICBM152 template.
The 0.5 mm sampling of the template is finer than that of the scans:

- T1w: spoiled gradient echo, sagittal, 140 contiguous 1 mm slices,
  TR 18 ms, TE 10 ms, flip angle 30°.
- PDw and T2w: dual-contrast fast spin echo, axial, TR 3300 ms, TE 34 ms and 120 ms,
  2 mm slices.

## Methods

Each scan was corrected for intensity non-uniformity (N3; Sled et al., 1998),
its intensities scaled linearly to the range of the ICBM152 template,
registered linearly (nine parameters) to the ICBM152 stereotaxic space with `mritotal`
(Collins et al., 1994), and brain-masked with BET (Smith, 2002).

The T1w average was then built iteratively, starting from the linear ICBM152 template:
at each iteration, every scan was registered nonlinearly to the current average with ANIMAL
(Collins et al., 1995), and a new average was computed from the registered scans,
with registrations at finer scales as the iterations went on (20 iterations until convergence).
The T2w and PDw averages were made with the deformations estimated on the T1w scans.

No paper describes the 0.5 mm version. The histories recorded in the MNI's files show each
average computed in April 2009 from 152 subject images at 0.5 mm.

## Files

The files come from the MNI's NIfTI distribution (`mni_icbm152_nlin_asym_09b_nifti.zip`), in RAS
orientation, with their coordinates labelled as MNI152 space (NIfTI sform and qform codes 4).
The three averages are stored as int16 with a scaling slope (`scl_slope` about 0.003,
`scl_inter` 0; `scripts/rescale_intensities.py`), so they read as the MNI's values within 0.0017.
Their grid starts at the same voxel centre as that of the 2009a templates (-98, -134, -72 mm), so
every voxel centre of 2009a is also one of 2009b.
The copies added to TemplateFlow in March 2022 held the MNI's values rescaled so that their 99.9th
percentile was 10000, rounded to whole numbers; they were replaced in December 2026. Until
November 2026, DataLad installations through the TemplateFlow superdataset got the first upload
of this template instead, whose averages had been truncated to whole numbers (see `CHANGES`).

| Files | Content |
|---|---|
| `res-1` `T1w`, `T2w`, `PDw` | The averages, at 0.5 mm (394 × 466 × 378 voxels) |
| `res-1` `R1map`, `R2starmap`, `PDmap` | AHEAD 7T quantitative MRI population median maps (`N = 105`, ages 18–80 years; Bazin et al., 2022; Alkemade et al., 2020), reoriented from upstream RPS to canonical RAS+ (`float32`, `CC-BY-4.0`) |
| `atlas-Xiao2019` (`res-1` `dseg`) | Manual subcortical segmentation of 11 bilateral structures (22 labels; Xiao et al., 2019; `CC-BY-4.0`; see `docs/atlases/Xiao2019.md`) |
| `atlas-Lau2020ZI` (`hemi-{L,R}`, `res-1` `mask` and `probseg`) | 7T MRI binary masks and probabilistic maps of 12 bilateral structures in the zona incerta region (48 images; Lau et al., 2020; `CC-BY-4.0`; see `docs/atlases/Lau2020ZI.md`) |

### Added Atlases and Quantitative MRI Maps

- **`atlas-Xiao2019`** (`scripts/curate_atlases_and_qmri.py`): Official July 2019 OSF release (`ICBM2009b_asym-SubCorSeg-500um.nii` from `https://doi.org/10.17605/OSF.IO/XKQB3`), stored as unscaled `int16` on the exact `res-1` grid (`394 × 466 × 378`, `0.5 mm`, RAS+, origin `[-98, -134, -72]`). The co-registered BigBrain histology volumes in the same OSF project are excluded because BIDS and TemplateFlow 2.0 do not define a volumetric histology suffix.
- **`atlas-Lau2020ZI`** (`scripts/curate_atlases_and_qmri.py`): Official OSF release (`https://osf.io/c8p5n/`) on the exact `res-1` grid. Because anatomical labels overlap hierarchically (for example, `ZI` contains `rZI` and `cZI`, and `hfields` contains `hf`, `fl`, `ft`, and `fct`), all 24 binary masks (`uint8`, unscaled) and 24 probability maps (`int16` scaled to `[0, 1]`) are stored losslessly rather than merged into a single discrete segmentation.
- **AHEAD 7T qMRI maps** (`scripts/curate_atlases_and_qmri.py`): Population median `R1map`, `R2starmap`, and `PDmap` volumes (`ahead_qmri2_mni09b_med_{r1,r2,pd}map_n105.nii.gz`) from the Amsterdam Ultra-high field adult lifespan database (`https://doi.org/10.21942/uva.19646364.v3`), reoriented losslessly from upstream `RPS` to canonical `RAS+` on the exact `res-1` grid (verified left-right asymmetric). Upstream QSM, iron, and myelin maps are excluded because TemplateFlow 2.0 does not define volumetric suffixes for those contrasts.
- **CIT168 note**: The CIT168 subcortical atlas (Pauli et al., 2018; `https://osf.io/jkzwp/`, v1.1.0) does not release a native `MNI152NLin2009bAsym` (0.5 mm) grid; its MNI release is in 1 mm `MNI152NLin2009cAsym` space (`193 × 229 × 193`), so it is not resampled into this template.

## License

The base template is distributed under the MNI's copyright notice (`LicenseRef-HPND-MNI`, in `LICENSE`).
The added `atlas-Xiao2019` parcellation, `atlas-Lau2020ZI` atlas, and AHEAD quantitative MRI maps are distributed under `CC-BY-4.0`, as recorded in `tpl-MNI152NLin2009bAsym_atlases.tsv`, `atlas-*_description.json`, and the AHEAD JSON sidecars.

## References

- Alkemade A, Mulder MJ, Groot JM, Isaacs BR, van Berendonk N, Lute N, Isherwood SJS, Bazin PL,
  Forstmann BU (2020). The Amsterdam Ultra-high field adult lifespan database (AHEAD): A freely
  available multimodal 7 Tesla submillimeter magnetic resonance imaging database. NeuroImage
  221:117200. https://doi.org/10.1016/j.neuroimage.2020.117200
- Bazin PLEA, Forstmann BU, Alkemade A, Miletić S, Isherwood SJS (2022). AHEAD quantitative MRI
  templates (MNI2009b) [Data set]. University of Amsterdam / Amsterdam University of Applied
  Sciences. https://doi.org/10.21942/uva.19646364.v3
- Collins DL, Neelin P, Peters TM, Evans AC (1994). Automatic 3D intersubject registration of MR
  volumetric data in standardized Talairach space. J Comput Assist Tomogr 18(2):192-205.
  https://doi.org/10.1097/00004728-199403000-00005
- Collins DL, Holmes CJ, Peters TM, Evans AC (1995). Automatic 3-D model-based neuroanatomical
  segmentation. Hum Brain Mapp 3(3):190-208. https://doi.org/10.1002/hbm.460030304
- Fonov VS, Evans AC, McKinstry RC, Almli CR, Collins DL (2009). Unbiased nonlinear average
  age-appropriate brain templates from birth to adulthood. NeuroImage 47(S1):S102.
  https://doi.org/10.1016/S1053-8119(09)70884-5
- Fonov V, Evans AC, Botteron K, Almli CR, McKinstry RC, Collins DL (2011). Unbiased average
  age-appropriate atlases for pediatric studies. NeuroImage 54(1):313-327.
  https://doi.org/10.1016/j.neuroimage.2010.07.033
- Lau JC, Xiao Y, Haast RAM, Gilmore G, Uludag K, MacDougall KW, Menon RS, Parrent AG, Peters TM,
  Khan AR (2020). Direct visualization and characterization of the human zona incerta and
  surrounding structures. Hum Brain Mapp 41(16):4500-4517. https://doi.org/10.1002/hbm.25137
- Mazziotta JC, Toga AW, Evans A, Fox P, Lancaster J (1995). A probabilistic atlas of the human
  brain: theory and rationale for its development. NeuroImage 2(2):89-101.
  https://doi.org/10.1006/nimg.1995.1012
- Sled JG, Zijdenbos AP, Evans AC (1998). A nonparametric method for automatic correction of
  intensity nonuniformity in MRI data. IEEE Trans Med Imaging 17(1):87-97.
  https://doi.org/10.1109/42.668698
- Smith SM (2002). Fast robust automated brain extraction. Hum Brain Mapp 17(3):143-155.
  https://doi.org/10.1002/hbm.10062
- Xiao Y, Lau JC, Anderson T, DeKraker J, Collins DL, Peters TM, Khan AR (2019). An accurate
  registration of the BigBrain dataset with the MNI PD25 and ICBM152 atlases. Sci Data 6:210.
  https://doi.org/10.1038/s41597-019-0217-0
