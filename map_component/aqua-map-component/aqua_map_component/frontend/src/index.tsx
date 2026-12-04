
import { FrontendRenderer } from "@streamlit/component-v2-lib";
import { StrictMode } from "react";
import { createRoot, Root } from "react-dom/client";

import MyComponent, {
  MyComponentDataShape,
  MyComponentStateShape
} from "./MyComponent";

const roots = new WeakMap<object, Root>();

const MyComponentRoot: FrontendRenderer<
  MyComponentStateShape,
  MyComponentDataShape
> = (component) => {

  const {
    data,
    parentElement,
    setTriggerValue
  } = component;

  let root = roots.get(parentElement);

  if (!root) {
    const rootElement = parentElement.querySelector(".react-root");

    if (!rootElement) {
      throw new Error("React root element not found");
    }

    root = createRoot(rootElement);
    roots.set(parentElement, root);
  }

  root.render(
    <StrictMode>
      <MyComponent
        name={data.name}
        selected_country={data.selected_country}
        setTriggerValue={setTriggerValue}
      />
    </StrictMode>
  );

  return () => {
    const currentRoot = roots.get(parentElement);

    if (currentRoot) {
      currentRoot.unmount();
      roots.delete(parentElement);
    }
  };
};

export default MyComponentRoot;
