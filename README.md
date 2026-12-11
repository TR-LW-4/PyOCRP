# PyOCRP

PyOCRP is an open-source platform for optimizing container relocation problems.

## Description

The platform includes these problem families:

| Code | Setting |
| --- | --- |
| CRP-R | Distinct priorities, only containers above the current target may be relocated |
| CRP-U | Distinct priorities, any container on top of a stack may be relocated |
| CRP-D-R | Duplicate groups, restricted relocations |
| CRP-D-U | Duplicate groups, unrestricted relocations |
| CRP-O-R, CRP-O-U | Online arrival, distinct priorities |
| CRP-OG-R, CRP-OG-U | Online arrival, duplicate groups |
| CRP-Stow-R, CRP-Stow-U | A stowage plan fixes the vessel slot of each container |

## Installation

Python dependencies:

```bash
pip install -r requirements.txt
```

Build the page:

```bash
cd web/frontend
npm install
npm run build
cd ../..
```

## Start the GUI

```bash
python PyOCRP.py
```

Open http://127.0.0.1:8000. On the Test workbench, choose a problem, an algorithm, and the instances, then start the run. After the run, the yard playback shows each retrieval and relocation. Saved results from several algorithms are compared on the Compare page.

## Command line

This example runs CM on the 40 Caserta instances of class 3-3:

```bash
python PyOCRP.py --problem CRP-R --algo CM --benchmark caserta --size 3-3
```