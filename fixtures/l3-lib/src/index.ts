// 示例库入口：导出面即公开 API 契约
export interface FormatOptions {
  separator?: string
}

export function formatList(items: string[], options: FormatOptions = {}): string {
  return items.join(options.separator ?? ', ')
}
