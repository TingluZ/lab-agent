import request from '@/utils/request'

//login request
export function loginApi(data) {
  return request({
    url: 'api/auth/login',
    method: 'post',
    data
  })
}
