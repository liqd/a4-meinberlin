import { fixupPluginRules } from '@eslint/compat'
import { defineConfig, globalIgnores } from 'eslint/config'
import { createNodeResolver, importX } from 'eslint-plugin-import-x'
import jsxA11y from 'eslint-plugin-jsx-a11y'
import { neostandard } from 'neostandard'

export default defineConfig([
  globalIgnores([
    'node_modules/**',
    '.venv/**',
    'venv/**',
    '**/static/**',
    'meinberlin/assets/berlin_js/**'
  ]),
  ...neostandard({
    env: ['browser', 'commonjs', 'jquery', 'jest']
  }),
  {
    ...jsxA11y.flatConfigs.recommended,
    plugins: {
      'jsx-a11y': fixupPluginRules(jsxA11y)
    },
    rules: {
      ...jsxA11y.flatConfigs.recommended.rules,
      'jsx-a11y/no-onchange': 'off'
    }
  },
  importX.flatConfigs.recommended,
  {
    settings: {
      'import-x/core-modules': ['django'],
      'import-x/resolver-next': [
        createNodeResolver({ extensions: ['.js', '.jsx'] })
      ]
    }
  },
  {
    files: ['**/*.{js,jsx,cjs,mjs}'],
    rules: {
      'no-unused-vars': ['error', {
        args: 'none',
        caughtErrors: 'none',
        ignoreRestSiblings: true,
        vars: 'all',
        varsIgnorePattern: '^React$'
      }],
      '@stylistic/indent': ['error', 2, {
        SwitchCase: 1,
        VariableDeclarator: 1,
        outerIIFEBody: 1,
        MemberExpression: 1,
        FunctionDeclaration: { parameters: 1, body: 1 },
        FunctionExpression: { parameters: 1, body: 1 },
        CallExpression: { arguments: 1 },
        ArrayExpression: 1,
        ObjectExpression: 1,
        ImportDeclaration: 1,
        flatTernaryExpressions: false,
        ignoreComments: false,
        assignmentOperator: 'off',
        ignoredNodes: [
          'TemplateLiteral *',
          'JSXElement',
          'JSXElement > *',
          'JSXAttribute',
          'JSXIdentifier',
          'JSXNamespacedName',
          'JSXMemberExpression',
          'JSXSpreadAttribute',
          'JSXExpressionContainer',
          'JSXOpeningElement',
          'JSXClosingElement',
          'JSXFragment',
          'JSXOpeningFragment',
          'JSXClosingFragment',
          'JSXText',
          'JSXEmptyExpression',
          'JSXSpreadChild'
        ],
        offsetTernaryExpressions: { CallExpression: false, AwaitExpression: false, NewExpression: false }
      }]
    }
  },
  {
    files: ['**/*.jsx'],
    rules: {
      '@stylistic/jsx-quotes': ['error', 'prefer-double'],
      '@stylistic/jsx-indent': ['error', 2, {
        checkAttributes: false,
        indentLogicalExpressions: true
      }]
    }
  }
])
