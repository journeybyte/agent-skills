import axios from 'axios'

// 统一请求封装：拦截器里集中处理错误码与提示
export const request = axios.create({ baseURL: '/api', timeout: 10000 })

request.interceptors.response.use(
  (res) => res.data,
  (error) => {
    const code = error?.response?.data?.code
    if (code) console.warn('业务错误', code)
    return Promise.reject(error)
  },
)
