#!/usr/bin/env python3
"""Curate atlas-Xiao2019, atlas-Lau2020ZI, and AHEAD qMRI maps for tpl-MNI152NLin2009bAsym.

Upstream sources (all CC-BY-4.0):
1. Xiao et al. (2019) Manual Subcortical Segmentations on ICBM2009b Asym (22 labels / 11 structures)
   https://osf.io/xkqb3/ (DOI: 10.17605/OSF.IO/XKQB3)
2. Lau et al. (2020) Human Zona Incerta Atlas in MNI152NLin2009bAsym (12 structures x L/R, binary + prob)
   https://osf.io/c8p5n/ (DOI: 10.1002/hbm.25137)
3. Alkemade et al. (2020) / Bazin et al. AHEAD 7T quantitative MRI templates in MNI2009bAsym
   https://doi.org/10.21942/uva.19646364.v3 (median R1map, R2starmap, PDmap; reoriented RPS -> RAS+)
"""

from __future__ import annotations

import argparse
import csv
import json
import pathlib
import urllib.request

import nibabel as nb
import numpy as np

EXPECTED_SHAPE = (394, 466, 378)
EXPECTED_ZOOMS = (0.5, 0.5, 0.5)
EXPECTED_ORIGIN = (-98.0, -134.0, -72.0)

XIAO_ABBREV = {
    "red nucleus": "RN",
    "substantia nigra": "SN",
    "subthalamic nucleus": "STN",
    "caudate": "Caud",
    "putamen": "Put",
    "globus pallidus externa": "GPe",
    "globus pallidus interna": "GPi",
    "thalamus": "Thal",
    "hippocampus": "Hipp",
    "nucleus accumbens": "NAcc",
    "amygdala": "Amyg",
}

LAU_STRUCTS = [
    "ZI",
    "rZI",
    "cZI",
    "ZIR",
    "STN",
    "RN",
    "hfields",
    "hf",
    "fl",
    "ft",
    "fct",
    "ml",
]

AHEAD_MAPS = [
    (
        "ahead_qmri2_mni09b_med_r1map_n105.nii.gz",
        "https://ndownloader.figshare.com/files/34892901",
        "tpl-MNI152NLin2009bAsym_res-1_R1map.nii.gz",
        {
            "License": "CC-BY-4.0",
            "Description": (
                "Population median 7T quantitative R1 map (N=105 adults, ages 18-80 years) "
                "from the AHEAD database co-registered to MNI152NLin2009bAsym at 0.5 mm "
                "(reoriented from upstream RPS storage to canonical RAS+)."
            ),
            "Units": "s^-1",
            "Authors": ["Bazin PLEA", "Forstmann BU", "Alkemade A", "Miletic S", "Isherwood SJS"],
            "ReferencesAndLinks": [
                "https://doi.org/10.21942/uva.19646364.v3",
                "https://doi.org/10.1016/j.neuroimage.2020.117200",
            ],
        },
    ),
    (
        "ahead_qmri2_mni09b_med_r2map_n105.nii.gz",
        "https://ndownloader.figshare.com/files/34892907",
        "tpl-MNI152NLin2009bAsym_res-1_R2starmap.nii.gz",
        {
            "License": "CC-BY-4.0",
            "Description": (
                "Population median 7T quantitative R2* map (N=105 adults, ages 18-80 years) "
                "from the AHEAD database co-registered to MNI152NLin2009bAsym at 0.5 mm "
                "(reoriented from upstream RPS storage to canonical RAS+)."
            ),
            "Units": "s^-1",
            "Authors": ["Bazin PLEA", "Forstmann BU", "Alkemade A", "Miletic S", "Isherwood SJS"],
            "ReferencesAndLinks": [
                "https://doi.org/10.21942/uva.19646364.v3",
                "https://doi.org/10.1016/j.neuroimage.2020.117200",
            ],
        },
    ),
    (
        "ahead_qmri2_mni09b_med_pdmap_n105.nii.gz",
        "https://ndownloader.figshare.com/files/41498217",
        "tpl-MNI152NLin2009bAsym_res-1_PDmap.nii.gz",
        {
            "License": "CC-BY-4.0",
            "Description": (
                "Population median 7T quantitative proton density (PD) map (N=105 adults, "
                "ages 18-80 years) from the AHEAD database co-registered to MNI152NLin2009bAsym "
                "at 0.5 mm (reoriented from upstream RPS storage to canonical RAS+)."
            ),
            "Authors": ["Bazin PLEA", "Forstmann BU", "Alkemade A", "Miletic S", "Isherwood SJS"],
            "ReferencesAndLinks": [
                "https://doi.org/10.21942/uva.19646364.v3",
                "https://doi.org/10.1016/j.neuroimage.2020.117200",
            ],
        },
    ),
]


def ensure_file(path: pathlib.Path, url: str) -> pathlib.Path:
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(url, path)
    return path


def verify_canonical_grid(img: nb.Nifti1Image) -> tuple[nb.Nifti1Image, np.ndarray]:
    can = nb.as_closest_canonical(img)
    aff = can.affine.astype(np.float64)
    assert can.shape == EXPECTED_SHAPE, f"Shape mismatch: {can.shape} != {EXPECTED_SHAPE}"
    assert np.allclose(can.header.get_zooms()[:3], EXPECTED_ZOOMS, atol=1e-4), can.header.get_zooms()
    assert np.allclose(aff[:3, 3], EXPECTED_ORIGIN, atol=1e-3), aff[:3, 3]
    assert nb.aff2axcodes(aff) == ("R", "A", "S"), nb.aff2axcodes(aff)
    return can, aff


def save_nifti(data: np.ndarray, aff: np.ndarray, out_path: pathlib.Path, dtype, slope=1.0, inter=0.0) -> None:
    hdr = nb.Nifti1Header()
    hdr.set_data_dtype(dtype)
    hdr.set_xyzt_units("mm")
    hdr.set_slope_inter(slope, inter)
    if slope != 1.0 or inter != 0.0:
        img = nb.Nifti1Image(data.astype(np.float32), aff, hdr)
        img.header.set_data_dtype(dtype)
        img.header.set_slope_inter(slope, inter)
    else:
        img = nb.Nifti1Image(data.astype(dtype), aff, hdr)
        img.header.set_slope_inter(1.0, 0.0)
    img.set_sform(aff, code=4)
    img.set_qform(aff, code=4)
    nb.save(img, str(out_path))


def save_scaled_int16(data: np.ndarray, aff: np.ndarray, out_path: pathlib.Path) -> None:
    arr = np.nan_to_num(data.astype(np.float64), nan=0.0, posinf=0.0, neginf=0.0)
    arr = np.maximum(arr, 0.0)
    vmax = float(arr.max())
    assert vmax > 0.0, f"Constant zero image: {out_path}"
    slope = vmax / 32767.0
    stored = np.clip(np.rint(arr / slope), 0, 32767).astype(np.int16)
    out = nb.Nifti1Image(stored, aff)
    out.set_data_dtype(np.int16)
    out.header.set_slope_inter(slope, 0.0)
    out.header.set_xyzt_units("mm")
    out.set_sform(aff, code=4)
    out.set_qform(aff, code=4)
    nb.save(out, str(out_path))


def curate_xiao(cache_dir: pathlib.Path, out_dir: pathlib.Path) -> None:
    nii_p = ensure_file(cache_dir / "xiao2019/ICBM2009b_asym-SubCorSeg-500um.nii", "https://osf.io/download/dc3qg/")
    csv_p = ensure_file(cache_dir / "xiao2019/subcortical-labels.csv", "https://osf.io/download/7w2dy/")

    can, aff = verify_canonical_grid(nb.load(str(nii_p)))
    raw = np.asanyarray(can.dataobj)
    rounded = np.rint(raw)
    assert np.allclose(raw, rounded, atol=1e-5), "Non-integer values in Xiao2019 Asym segmentation"
    data_i16 = rounded.astype(np.int16)
    assert sorted(int(x) for x in np.unique(data_i16) if x > 0) == list(range(1, 23))

    save_nifti(
        data_i16,
        aff,
        out_dir / "tpl-MNI152NLin2009bAsym_atlas-Xiao2019_res-1_dseg.nii.gz",
        np.int16,
    )

    tsv_path = out_dir / "tpl-MNI152NLin2009bAsym_atlas-Xiao2019_dseg.tsv"
    with csv_p.open("r", encoding="utf-8") as in_fh, tsv_path.open(
        "w", encoding="utf-8", newline="\n"
    ) as out_fh:
        reader = csv.DictReader(in_fh)
        writer = csv.writer(out_fh, delimiter="\t", lineterminator="\n")
        writer.writerow(["index", "name", "abbreviation", "hemisphere"])
        for row in reader:
            idx = int(row["Label"])
            low = row["Nuclei"].strip().lower()
            if low.startswith("left "):
                hemi, struct = "L", low[len("left ") :]
                clean_name = f"Left {struct}"
            elif low.startswith("right "):
                hemi, struct = "R", low[len("right ") :]
                clean_name = f"Right {struct}"
            else:
                raise ValueError(f"Unexpected label name: {row['Nuclei']!r}")
            writer.writerow([idx, clean_name, f"{XIAO_ABBREV[struct]}_{hemi}", hemi])

    sidecar = {
        "hemisphere": {
            "Description": "Anatomical hemisphere of the bilateral subcortical structure.",
            "Levels": {"L": "left", "R": "right"},
        }
    }
    (out_dir / "tpl-MNI152NLin2009bAsym_atlas-Xiao2019_dseg.json").write_text(
        json.dumps(sidecar, indent=2) + "\n", encoding="utf-8"
    )


def curate_lau2020zi(cache_dir: pathlib.Path, out_dir: pathlib.Path) -> None:
    bin_dir = cache_dir / "lau2020zi/binary"
    prob_dir = cache_dir / "lau2020zi/prob"
    for hemi in ("L", "R"):
        for struct in LAU_STRUCTS:
            # Binary mask -> uint8 unscaled
            bpath = bin_dir / f"SNSX32NLin2020Asym_space-MNI152NLin2009bAsym_hemi-{hemi}_desc-{struct}_mask.nii.gz"
            can, aff = verify_canonical_grid(nb.load(str(bpath)))
            bdata = (np.asanyarray(can.dataobj) > 0.5).astype(np.uint8)
            assert int(bdata.sum()) > 0, f"Empty mask: {bpath}"
            save_nifti(
                bdata,
                aff,
                out_dir / f"tpl-MNI152NLin2009bAsym_hemi-{hemi}_atlas-Lau2020ZI_res-1_desc-{struct}_mask.nii.gz",
                np.uint8,
            )

            # Probabilistic map -> scaled int16 clamped [0, 1]
            ppath = prob_dir / f"SNSX32NLin2020Asym_space-MNI152NLin2009bAsym_{struct}_{hemi}_prob.nii.gz"
            can_p, aff_p = verify_canonical_grid(nb.load(str(ppath)))
            pdata = np.clip(np.asanyarray(can_p.dataobj, dtype=np.float64), 0.0, 1.0)
            save_scaled_int16(
                pdata,
                aff_p,
                out_dir / f"tpl-MNI152NLin2009bAsym_hemi-{hemi}_atlas-Lau2020ZI_res-1_label-{struct}_probseg.nii.gz",
            )


def curate_ahead(cache_dir: pathlib.Path, out_dir: pathlib.Path) -> None:
    for src_name, url, dst_name, sidecar in AHEAD_MAPS:
        src_p = ensure_file(cache_dir / "ahead09b" / src_name, url)
        can, aff = verify_canonical_grid(nb.load(str(src_p)))
        data = can.get_fdata(dtype=np.float64)
        save_scaled_int16(data, aff, out_dir / dst_name)
        json_name = dst_name.replace(".nii.gz", ".json")
        (out_dir / json_name).write_text(json.dumps(sidecar, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache-dir", type=pathlib.Path, default=pathlib.Path("."))
    parser.add_argument("--out-dir", type=pathlib.Path, default=pathlib.Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    curate_xiao(args.cache_dir, args.out_dir)
    curate_lau2020zi(args.cache_dir, args.out_dir)
    curate_ahead(args.cache_dir, args.out_dir)
    print("Curated Xiao2019, Lau2020ZI, and AHEAD qMRI maps for tpl-MNI152NLin2009bAsym.")


if __name__ == "__main__":
    main()
