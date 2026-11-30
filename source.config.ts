import {
  defineConfig,
  defineDocs,
  frontmatterSchema,
} from 'fumadocs-mdx/config';

// `seoTitle` and `seoDescription` override what search results show for a
// page, without changing its heading, sidebar entry or lead line.
export const docs = defineDocs({
  dir: 'content/docs',
  docs: {
    schema: frontmatterSchema.extend({
      seoTitle: frontmatterSchema.shape.title.optional(),
      seoDescription: frontmatterSchema.shape.title.optional(),
    }),
  },
});

export default defineConfig();
