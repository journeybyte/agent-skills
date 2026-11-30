#!/usr/bin/env node
// 仓库自检：校验技能文档的结构规范与引用一致性，避免文档之间互相漂移
import { readFileSync, readdirSync, statSync, existsSync } from 'node:fs'
import { join, resolve, dirname, basename } from 'node:path'
import { fileURLToPath } from 'node:url'

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..')
const errors = []
const rel = (p) => p.replace(ROOT, '').replace(/^[\\/]/, '')
const err = (file, msg) => errors.push(`${rel(file)}: ${msg}`)

// 递归收集文件，跳过依赖与产物目录
function walk(dir, out = []) {
  if (!existsSync(dir)) return out
  for (const name of readdirSync(dir)) {
    if (['node_modules', '.git', 'dist', 'build', 'coverage'].includes(name)) continue
    const full = join(dir, name)
    if (statSync(full).isDirectory()) walk(full, out)
    else out.push(full)
  }
  return out
}

const allFiles = walk(ROOT).filter((f) => f.endsWith('.md') || f.endsWith('.mjs'))

// 1. frontmatter name 必须与技能目录名一致
for (const skillFile of walk(join(ROOT, 'skills')).filter((f) => basename(f) === 'SKILL.md')) {
  const text = readFileSync(skillFile, 'utf8')
  const m = /^---\r?\n([\s\S]*?)\r?\n---/.exec(text)
  if (!m) {
    err(skillFile, '缺少 YAML frontmatter')
    continue
  }
  const name = /^name:\s*(.+)$/m.exec(m[1])?.[1]?.trim()
  const dir = basename(dirname(skillFile))
  if (name !== dir) err(skillFile, `frontmatter name「${name}」与目录名「${dir}」不一致`)
  if (!/^description:/m.test(m[1])) err(skillFile, 'frontmatter 缺少 description')
}

// 2. references 引用必须真实存在；3. 代码围栏成对；4. 表格列数一致
for (const file of allFiles.filter((f) => f.endsWith('.md'))) {
  const text = readFileSync(file, 'utf8')
  const lines = text.split(/\r?\n/)
  const dir = dirname(file)
  const inSkills = file.startsWith(join(ROOT, 'skills'))
  const skillRoot = file.includes(`${join('references', '')}`) ? join(dir, '..') : dir

  if (inSkills) {
    for (const [, ref] of text.matchAll(/references\/([\w.-]+\.md)/g)) {
      if (!existsSync(join(skillRoot, 'references', ref)) && !existsSync(join(dir, 'references', ref))) {
        err(file, `引用的 references/${ref} 不存在`)
      }
    }
    // references 目录内允许直接写同级文件名，同样校验是否存在
    for (const name of ['behavior', 'examples', 'feedback', 'products', 'profiles', 'quickref']) {
      if (text.includes(`${name}.md`) && !text.includes(`references/${name}.md`) && !existsSync(join(skillRoot, 'references', `${name}.md`))) {
        err(file, `引用的 ${name}.md 在 references/ 下不存在`)
      }
    }
  }

  const fences = lines.filter((l) => l.trimStart().startsWith('```')).length
  if (fences % 2 !== 0) err(file, `代码围栏不成对（${fences} 个）`)

  let inFence = false
  let table = []
  const flush = () => {
    if (table.length > 1) {
      const cols = table.map((t) => (t.line.match(/(?<!\\)\|/g) || []).length)
      if (new Set(cols).size > 1) {
        err(file, `表格列数不一致：第 ${table[0].no} 行起`)
      }
    }
    table = []
  }
  lines.forEach((line, i) => {
    if (line.trimStart().startsWith('```')) {
      inFence = !inFence
      flush()
      return
    }
    if (!inFence && line.trimStart().startsWith('|')) table.push({ no: i + 1, line })
    else flush()
  })
  flush()
}

// 5. feedback.md 必须定义全部 6 种状态前缀
const feedback = join(ROOT, 'skills/project-docs/references/feedback.md')
if (!existsSync(feedback)) err(feedback, '文件不存在')
else {
  const text = readFileSync(feedback, 'utf8')
  for (const p of ['未动', '修订', '新增', '已删除', '重写', '降级']) {
    if (!text.includes(`\`[${p}]\``)) err(feedback, `缺少状态前缀 [${p}]`)
  }
}

// 6. examples.md 的交付摘要项数必须符合 feedback.md 约定
const examples = join(ROOT, 'skills/project-docs/references/examples.md')
if (!existsSync(examples)) err(examples, '文件不存在')
else {
  const text = readFileSync(examples, 'utf8')
  for (const block of text.matchAll(/```[\w]*\r?\n([\s\S]*?)```/g)) {
    const body = block[1]
    if (!body.includes('文件状态')) continue
    const items = [...body.matchAll(/^(\d)\.\s/gm)].map((m) => Number(m[1])).sort()
    const expected = body.includes('模式与档位') ? [1, 2, 3, 4, 5, 6] : [2, 6]
    if (items.join(',') !== expected.join(',')) {
      err(examples, `交付摘要项数应为 ${expected.join('/')}，实际为 ${items.join('/')}`)
    }
  }
}

// 7. README 必须登记 references 下的全部文件与工具脚本
const readme = join(ROOT, 'README.md')
if (!existsSync(readme)) err(readme, '文件不存在')
else {
  const text = readFileSync(readme, 'utf8')
  const mustMention = [
    ...walk(join(ROOT, 'skills')).filter((f) => f.includes(`${join('references', '')}`)),
    ...walk(join(ROOT, 'scripts')),
  ]
  for (const f of mustMention) {
    if (!text.includes(basename(f))) err(readme, `未登记 ${rel(f)}`)
  }
  if (!/check-skills\.mjs/.test(text)) err(readme, '未说明自检脚本用法')
}

// 8. 行为准则必须独立成文件并被 SKILL.md 引用
for (const skill of ['project-docs']) {
  const skillFile = join(ROOT, 'skills', skill, 'SKILL.md')
  const behavior = join(ROOT, 'skills', skill, 'references', 'behavior.md')
  if (!existsSync(behavior)) err(behavior, '行为准则文件不存在')
  else if (!readFileSync(skillFile, 'utf8').includes('references/behavior.md')) {
    err(skillFile, '未引用 references/behavior.md')
  }
}

if (errors.length) {
  console.error(`自检失败，共 ${errors.length} 项：`)
  for (const e of errors) console.error(`  - ${e}`)
  process.exit(1)
}
console.log(`自检通过：${allFiles.length} 个文件`)
