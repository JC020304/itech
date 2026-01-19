const app = getApp()

Page({
  data: {
    contractName: '',
    filePath: '',
    fileName: '',
    uploading: false
  },

  onNameInput(e) {
    this.setData({
      contractName: e.detail.value
    })
  },

  chooseFile() {
    wx.chooseMessageFile({
      count: 1,
      type: 'all',
      success: (res) => {
        const file = res.tempFiles[0]
        this.setData({
          filePath: file.path,
          fileName: file.name
        })
      }
    })
  },

  uploadContract() {
    if (!this.data.contractName || !this.data.filePath) {
      wx.showToast({ title: 'Please fill all fields', icon: 'none' })
      return
    }

    this.setData({ uploading: true })
    const userId = app.globalData.userId || wx.getStorageSync('user_id')

    wx.uploadFile({
      url: `${app.globalData.baseUrl}/api/contracts/upload`,
      filePath: this.data.filePath,
      name: 'file',
      header: {
        'x-user-id': userId
      },
      formData: {
        'contract_name': this.data.contractName
      },
      success: (res) => {
        console.log(res.data)
        wx.showToast({ title: 'Uploaded!', icon: 'success' })
        setTimeout(() => {
          wx.navigateBack()
        }, 1500)
      },
      fail: (err) => {
        console.error(err)
        wx.showToast({ title: 'Upload Failed', icon: 'none' })
      },
      complete: () => {
        this.setData({ uploading: false })
      }
    })
  }
})
