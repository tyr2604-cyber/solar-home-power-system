import js from "@eslint/js";
import globals from "globals";

export default [
  { ignores: ["docs/assets/vendor/**", "node_modules/**"] },
  js.configs.recommended,
  {
    files: ["docs/assets/js/**/*.js"],
    languageOptions: { ecmaVersion: 2023, sourceType: "module", globals: { ...globals.browser } },
    rules: {
      "no-unused-expressions": ["error", { allowTernary: true }],
      "prefer-const": "error",
      "eqeqeq": ["error", "always"],
      "no-console": ["warn", { allow: ["warn"] }],
    },
  },
  {
    files: ["tests/web/**/*.js", "tools/cards/**/*.mjs", "playwright.config.js"],
    languageOptions: { ecmaVersion: 2023, sourceType: "module", globals: { ...globals.node, ...globals.browser } },
  },
];
