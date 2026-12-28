---
title: Aerodrome Directory
card:
  section: VATNZ
markers:
  NZAA: [60.62, 25.02]
  NZCH: [46.42, 66.18]
  NZDN: [34.19, 81.20]
  NZHN: [64.27, 30]
  NZMF: [21.05, 74.27]
  NZNR: [73.25, 41.20]
  NZNS: [50.80, 51.33]
  NZNV: [24.30, 85.20]
  NZOH: [63.83, 45.11]
  NZPM: [64.72, 46.18]
  NZPP: [60.93, 50.53]
  NZQN: [25.43, 76.04]
  NZRO: [72.80, 33.64]
  NZTG: [69.44, 29.38]
  NZWB: [55.29, 52.76]
  NZWN: [59.89, 51.60]
  NZWP: [59.25, 24.13]
---

This section covers aerodrome specific procedures, separated by airspace class.

!!! tip "Interactive Aerodrome Map"
    On a touch screen, tap the map to zoom in, then drag to explore. Select a marker to open its procedure. Hover over a marker or focus it with the keyboard to see its classification.

<style>
  #aerodrome-map {
    width: min(100%, 46rem);
    margin: 1.5rem auto 2rem;
  }

  #aerodrome-map button {
    display: block;
    margin: 0 auto 0.5rem;
    padding: 0.5rem 0.8rem;
    border: 1px solid var(--edge);
    border-radius: 0.4rem;
    background: var(--wash);
    color: var(--action);
    font-weight: 600;
    cursor: pointer;
  }

  #aerodrome-map .map-image {
    position: relative;
    cursor: zoom-in;
  }

  #map-window.zoomed {
    max-height: 65svh;
    overflow: auto;
    border: 1px solid var(--edge);
  }

  #map-window.zoomed .map-image {
    width: 2000px;
    cursor: auto;
  }

  #aerodrome-map img {
    display: block;
    width: 100%;
    height: auto;
  }

  #aerodrome-map .map-hotspots {
    position: absolute;
    inset: 0;
  }

  #aerodrome-map .map-hotspots a {
    position: absolute;
    margin: 1.18% 0 0 1.18%;
    transform: translate(-50%, -50%);
    width: max(6px, 1.5%);
    aspect-ratio: 1;
    background: #174d9d;
    border: 1px solid white;
    box-shadow: 0 0 0 1px #153256;
    border-radius: 50%;
    cursor: pointer;
  }

  #map-window.zoomed .map-hotspots a {
    border: 6px solid transparent;
    background-clip: padding-box;
  }

  @media (pointer: coarse) {
    #map-window:not(.zoomed) .map-hotspots a {
      pointer-events: none;
    }
  }

  #aerodrome-map .map-hotspots a:focus,
  #aerodrome-map .map-hotspots a:hover {
    z-index: 1;
    background: #ffcc45;
    outline: 3px solid #153256;
  }

  #aerodrome-map .aerodrome-placard {
    position: absolute;
    z-index: 2;
    width: min(18rem, 66%);
    left: clamp(0%, calc(var(--x) - 9rem), max(34%, 100% - 18rem));
    top: min(calc(var(--y) + 3%), 100% - 9rem);
    padding: 0.75rem 0.9rem;
    border: 1px solid #cbd5e1;
    border-radius: 0.4rem;
    background: #ffffff;
    box-shadow: 0 0.75rem 2rem rgba(15, 23, 42, 0.22);
    color: #111827;
    font-size: 0.78rem;
    line-height: 1.35;
    opacity: 0;
    pointer-events: none;
    transform: translateY(0.3rem);
    transition: opacity 160ms ease, transform 160ms ease;
  }

  #aerodrome-map .aerodrome-placard strong,
  #aerodrome-map .aerodrome-placard span {
    display: block;
  }

  #aerodrome-map .aerodrome-placard strong {
    margin-bottom: 0.2rem;
    font-size: 0.9rem;
  }

  #aerodrome-map .aerodrome-placard .aerodrome-cta {
    margin-top: 0.35rem;
    color: #475569;
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
  }

  #aerodrome-map .map-hotspots a:is(:hover, :focus) + .aerodrome-placard {
    opacity: 1 !important;
    transform: translateY(0);
  }

  #map-window.zoomed .aerodrome-placard {
    width: min(13rem, 72vw);
    left: calc(var(--x) + 1.18%);
    translate: -50% 0;
  }
</style>

<div id="aerodrome-map" aria-label="Interactive map of New Zealand aerodromes">
  <button type="button" aria-controls="map-window">Zoom in</button>
  <div id="map-window">
    <div class="map-image">
      <!-- aerodrome-markers -->
    </div>
  </div>
</div>

## Class C

Class C airspace is applied to CTRs at large international aerodromes, associated CTAs, and en‑route airspace covering principal domestic air routes.

In this airspace IFR and VFR traffic are separated from each other at all times. Within a CTR, IFR aircraft are separated from special VFR (operating below visual meteorological conditions) aircraft, and special VFR aircraft are separated from each other when visibility is less than 5 km.

Where separation is not being provided, air traffic controllers are required to pass appropriate traffic information to VFR aircraft about other VFR aircraft, or special VFR aircraft when visibility is less than 5 km. VFR aircraft, however, must maintain their own separation from each other.

All aircraft require an ATC clearance to be in Class C airspace.

## Class D

Class D airspace normally applies to CTRs and CTAs surrounding regional aerodromes, such as Rotorua and Nelson.

IFR aircraft are separated from other IFR aircraft, but VFR aircraft are not separated from any IFR or other VFR aircraft. Within a CTR only, during special VFR conditions, IFR aircraft are separated from special VFR aircraft, and pecial VFR aircraft are separated from other special VFR aircraft when visibility is less than 5 km.

Pilots of VFR and IFR aircraft operating within Class D airspace must use a good lookout to separate themselves from each other as ATC separation is not provided. 

## Tier 2 (Procedural Tower) Positions 

As per the [VATSIM Global Controller Administration Policy](https://vatsim.net/docs/policy/global-controller-administration-policy), the positions within VATNZ FIRs that are of a procedural nature fall under the Tier 2 Designation. In order to staff these positions, VATNZ controllers must undergo a Procedural Tower endorsement through the training department. More information on this course can be found on the [VATNZ Website](https://www.vatnz.net/training/courses/procedural-tower/)

Our procedural aerodromes are Gisborne (NZGS), Napier (NZNR), New Plymouth (NZNP), Nelson (NZNS), Dunedin (NZDN) and Invercargill (NZNV). These aerodromes are all Class D, therefore Class D airspace rules apply to these aerodromes. 

--8<-- "includes/abbreviations.md"

