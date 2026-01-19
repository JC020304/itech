const app = getApp()

Page({
  data: {
    inputText: '',
    messages: [
      { role: 'ai', type: 'text', content: 'Hello! I can help you with your insurance claims. Please describe your accident.' }
    ],
    scrollTop: 0
  },

  goToContracts() {
    wx.navigateTo({
      url: '/pages/contracts/list'
    })
  },

  onInputChange(e) {
    this.setData({
      inputText: e.detail.value
    })
  },

  sendMessage() {
    if (!this.data.inputText.trim()) return

    const text = this.data.inputText
    const newMsg = { role: 'user', type: 'text', content: text }
    
    this.setData({
      messages: [...this.data.messages, newMsg],
      inputText: '',
      scrollTop: 99999
    })

    const userId = app.globalData.userId || wx.getStorageSync('user_id')

    wx.request({
      url: `${app.globalData.baseUrl}/api/chat/message`,
      method: 'POST',
      header: {
        'x-user-id': userId
      },
      data: {
        message: text,
        history: []
      },
      success: (res) => {
        if (res.statusCode === 200) {
          const aiMsg = {
            role: 'ai',
            type: res.data.type,
            content: res.data.response,
            data: res.data.data
          }
          this.setData({
            messages: [...this.data.messages, aiMsg],
            scrollTop: 99999
          })
        } else {
          this.addSystemMessage('Error: ' + (res.data.detail || 'Unknown error'))
        }
      },
      fail: (err) => {
        console.error(err)
        this.addSystemMessage('Network Error. Is backend running?')
      }
    })
  },

  addSystemMessage(content) {
    this.setData({
      messages: [...this.data.messages, { role: 'ai', type: 'text', content: content }],
      scrollTop: 99999
    })
  }
})
