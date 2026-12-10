import request from '@/utils/request'

export function getUserInfo(data) {
  return request({
    url: '/api/user/me',
    method: 'get'
  })
}

export function updatePassword(data) {
  return request({
    url: '/api/user/password',
    method: 'put',
    data
  })
}
