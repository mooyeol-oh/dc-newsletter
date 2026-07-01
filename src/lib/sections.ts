export const SECTION_TAXONOMY = [
  { id: 'featured-issue', number: '01', name: 'Featured Issue' },
  { id: 'bim-digital-engineering', number: '02', name: 'BIM & Digital Engineering' },
  { id: 'reality-capture-digital-survey', number: '03', name: 'Reality Capture & Digital Survey' },
  { id: 'cde-gis', number: '04', name: 'CDE & GIS' },
  { id: 'smart-site-safety-intelligence', number: '05', name: 'Smart Site & Safety Intelligence' },
  { id: 'construction-automation-robotics', number: '06', name: 'Construction Automation & Robotics' },
  { id: 'ai-workflow-intelligence', number: '07', name: 'AI & Workflow Intelligence' },
  { id: 'research-insight', number: '08', name: 'Research Insight' },
] as const;

export const sectionNames = SECTION_TAXONOMY.map((section) => section.name);
