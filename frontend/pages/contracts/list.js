const app = getApp()

Page({
  data: {
    contracts: []
  },

  onShow() {
    this.fetchContracts()
  },

  goToAdd() {
    wx.navigateTo({
      url: '/pages/contracts/add'
    })
  },

  fetchContracts() {
    const userId = app.globalData.userId || wx.getStorageSync('user_id')
    wx.request({
      url: `${app.globalData.baseUrl}/api/contracts/list`,
      header: { 'x-user-id': userId },
      success: (res) => {
        if (res.statusCode === 200) {
          this.setData({
            contracts: res.data
          })
        }
      }
    })
  }
})
