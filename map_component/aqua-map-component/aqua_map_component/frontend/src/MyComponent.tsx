
import { FrontendRendererArgs } from "@streamlit/component-v2-lib";
import { FC, ReactElement, useEffect, useState } from "react";
import Plot from "react-plotly.js";

export type MyComponentStateShape = {
  country_clicked: string | null;
};

export type MyComponentDataShape = {
  name: string;
  selected_country: string | null;
};

export type MyComponentProps = Pick<
  FrontendRendererArgs<MyComponentStateShape, MyComponentDataShape>,
  "setTriggerValue"
> &
  MyComponentDataShape;

const countryCoords: Record<string, { lat: number; lon: number }> = {
  Panama: { lat: 8.5, lon: -80.0 },
  Canada: { lat: 56.0, lon: -106.0 },
  Colombia: { lat: 4.0, lon: -72.0 },
  "South Korea": { lat: 36.5, lon: 127.5 },
  Thailand: { lat: 15.0, lon: 101.0 },
  "United Kingdom": { lat: 54.0, lon: -2.0 },
  Portugal: { lat: 39.5, lon: -8.0 },
  "New Zealand": { lat: -41.0, lon: 174.0 },
  Burundi: { lat: -3.5, lon: 30.0 },
  Morocco: { lat: 31.5, lon: -6.0 }
};

const isoCodes = [
  "PAN", "CAN", "COL", "KOR", "THA",
  "GBR", "PRT", "NZL", "BDI", "MAR"
];

const countryNames = [
  "Panama", "Canada", "Colombia", "South Korea", "Thailand",
  "United Kingdom", "Portugal", "New Zealand", "Burundi", "Morocco"
];

const initialView = {
  center: { lat: 20, lon: 0 },
  scale: 1
};

const MyComponent: FC<MyComponentProps> = ({
  name,
  selected_country,
  setTriggerValue
}): ReactElement => {

  const [view, setView] = useState(initialView);
  const [resetVersion, setResetVersion] = useState(0);

  // 사이드바에서 국가를 선택하면 해당 국가로 이동
  useEffect(() => {
    if (selected_country && countryCoords[selected_country]) {
      setView({
        center: countryCoords[selected_country],
        scale: 4
      });
      setResetVersion(v => v + 1);
    } else {
      setView(initialView);
      setResetVersion(v => v + 1);
    }
  }, [selected_country]);

  // 지도 확대 및 축소 이벤트
  const handleRelayout = (eventData: any) => {

    const scaleValue =
      eventData["geo.projection.scale"] ??
      eventData["geo.projection.scale[0]"];

    const centerLat =
      eventData["geo.center.lat"] ??
      eventData["geo.center"]?.lat;

    const centerLon =
      eventData["geo.center.lon"] ??
      eventData["geo.center"]?.lon;

    const newScale = Number(scaleValue);

    // 원래 세계 지도 배율에 도달하면 중심 복귀
    if (Number.isFinite(newScale) && newScale <= 1.05) {
      setView(initialView);
      setResetVersion(v => v + 1);
      return;
    }

    // 확대 중에는 현재 배율과 중심을 유지
    setView(previous => ({
      scale: Number.isFinite(newScale)
        ? newScale
        : previous.scale,

      center: {
        lat: Number.isFinite(Number(centerLat))
          ? Number(centerLat)
          : previous.center.lat,

        lon: Number.isFinite(Number(centerLon))
          ? Number(centerLon)
          : previous.center.lon
      }
    }));
  };

  // 국가 클릭 이벤트
  const handleClick = (eventData: any) => {
    const clickedIso = eventData.points?.[0]?.location;

    if (typeof clickedIso === "string" && isoCodes.includes(clickedIso)) {
      setTriggerValue("country_clicked", clickedIso);
    }
  };

  const data = [
    {
      type: "choropleth" as const,
      locations: isoCodes,
      z: isoCodes.map(() => 1),
      text: countryNames,
      locationmode: "ISO-3" as const,
      colorscale: [
        [0, "#45D8F0"],
        [1, "#45D8F0"]
      ],
      showscale: false,
      hovertemplate: "%{text}<extra></extra>",
      marker: {
        line: {
          color: "#071A2A",
          width: 1
        }
      }
    }
  ];

  const layout = {
    paper_bgcolor: "#071A2A",
    plot_bgcolor: "#071A2A",
    margin: { l: 0, r: 0, t: 0, b: 0 },
    height: 750,
    dragmode: "pan" as const,
    uirevision: String(resetVersion),

    geo: {
      projection: {
        type: "natural earth" as const,
        scale: view.scale
      },
      bgcolor: "#071A2A",
      showocean: true,
      oceancolor: "#071A2A",
      showland: true,
      landcolor: "#16344A",
      showcountries: true,
      countrycolor: "#35566C",
      showframe: false,
      center: view.center
    }
  };

  const config = {
    responsive: true,
    scrollZoom: true,
    displayModeBar: false
  };

  return (
    <div
      aria-label={name}
      style={{ width: "100%", height: "750px" }}
    >
      <Plot
        data={data}
        layout={layout}
        config={config}
        style={{ width: "100%", height: "100%" }}
        useResizeHandler={true}
        onRelayout={handleRelayout}
        onClick={handleClick}
      />
    </div>
  );
};

export default MyComponent;
