// See https://observablehq.com/framework/config for documentation.
// Site settings: https://observablehq.com/framework/config
export default {
  title: "Dengue & a warming climate",

  // The pages listed in the sidebar on the left, in reading order
  pages: [
    {name: "Where dengue is common", path: "/map"},
    {name: "How warm is too warm?", path: "/temperature"},
    {name: "Does rain matter too?", path: "/rainfall"},
    {name: "Methods & limitations", path: "/methods"}
  ],

  head: '<link rel="icon" href="observable.png" type="image/png" sizes="32x32">',
  root: "src",
  sidebar: true,   // the page list on the left
  toc: false,      // no "Contents" box on the right
  pager: true      // "Next page" links at the bottom of each page
}; 