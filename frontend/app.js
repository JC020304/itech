App({
  onLaunch() {
    console.log('App Launch')
    // Mock User ID
    let userId = wx.getStorageSync('user_id')
    if (!userId) {
      userId = 'user_' + Math.random().toString(36).substr(2, 9)
      wx.setStorageSync('user_id', userId)
    }
    console.log('Current User ID:', userId)
    this.globalData.userId = userId
  },
  globalData: {
    userId: null,
    baseUrl: 'http://localhost:8000'
  }
})
