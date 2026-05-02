<template>
  <div class="app-container">
    <div v-if="!isLoggedIn" class="auth-container">
      <div class="auth-box">
        <h2>{{ isRegister ? '用户注册' : '用户登录' }}</h2>
        
        <div v-if="error" class="error-message">{{ error }}</div>
        <div v-if="success" class="success-message">{{ success }}</div>
        
        <form @submit.prevent="handleSubmit">
          <div class="form-group">
            <input 
              type="text" 
              v-model="form.username" 
              placeholder="用户名" 
              required
            />
          </div>
          
          <div class="form-group">
            <input 
              type="password" 
              v-model="form.password" 
              placeholder="密码" 
              required
            />
          </div>
          
          <div v-if="isRegister" class="form-group">
            <input 
              type="email" 
              v-model="form.email" 
              placeholder="邮箱（可选）" 
            />
          </div>
          
          <button type="submit" :disabled="isLoading">
            {{ isLoading ? '处理中...' : (isRegister ? '注册' : '登录') }}
          </button>
        </form>
        
        <p class="switch-mode">
          {{ isRegister ? '已有账号？' : '没有账号？' }}
          <a href="#" @click.prevent="switchMode">
            {{ isRegister ? '立即登录' : '立即注册' }}
          </a>
        </p>
      </div>
    </div>
    
    <div v-else class="chat-container">
      <div class="chat-header">
        <span>欢迎，{{ currentUser.username }}</span>
        <button @click="logout" class="logout-btn">退出登录</button>
      </div>
      
      <div class="chat-messages">
        <div 
          v-for="(msg, index) in messages" 
          :key="index"
          :class="['message', msg.sender === 'user' ? 'user-message' : 'bot-message']"
        >
          {{ msg.content }}
        </div>
      </div>
      
      <div v-if="error" class="error-message">{{ error }}</div>
      
      <div class="chat-input">
        <input 
          type="text" 
          v-model="inputMessage" 
          placeholder="输入消息..." 
          @keyup.enter="sendMessage"
        />
        <button @click="sendMessage" :disabled="isLoading">
          {{ isLoading ? '发送中...' : '发送' }}
        </button>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8001';

export default {
  name: 'App',
  data() {
    return {
      isLoggedIn: false,
      currentUser: null,
      isRegister: false,
      isLoading: false,
      error: '',
      success: '',
      form: {
        username: '',
        password: '',
        email: ''
      },
      messages: [],
      inputMessage: ''
    };
  },
  mounted() {
    const savedUser = localStorage.getItem('currentUser');
    if (savedUser) {
      this.currentUser = JSON.parse(savedUser);
      this.isLoggedIn = true;
    }
  },
  methods: {
    switchMode() {
      this.isRegister = !this.isRegister;
      this.error = '';
      this.success = '';
    },
    async handleSubmit() {
      this.error = '';
      this.success = '';
      this.isLoading = true;
      
      try {
        if (this.isRegister) {
          const response = await axios.post(`${API_BASE_URL}/register`, {
            username: this.form.username,
            password: this.form.password,
            email: this.form.email || null
          });
          this.success = response.data.message;
          setTimeout(() => {
            this.isRegister = false;
            this.success = '';
          }, 1500);
        } else {
          const response = await axios.post(`${API_BASE_URL}/login`, {
            username: this.form.username,
            password: this.form.password
          });
          this.currentUser = {
            user_id: response.data.user_id,
            username: response.data.username,
            email: response.data.email
          };
          localStorage.setItem('currentUser', JSON.stringify(this.currentUser));
          this.isLoggedIn = true;
          this.form.username = '';
          this.form.password = '';
          this.form.email = '';
        }
      } catch (err) {
        this.error = err.response?.data?.detail || '请求失败';
      } finally {
        this.isLoading = false;
      }
    },
    logout() {
      this.currentUser = null;
      this.isLoggedIn = false;
      this.messages = [];
      localStorage.removeItem('currentUser');
    },
    async sendMessage() {
      const message = this.inputMessage.trim();
      if (!message) return;
      
      this.messages.push({
        sender: 'user',
        content: message
      });
      
      this.inputMessage = '';
      this.isLoading = true;
      this.error = '';
      
      try {
        const response = await axios.post(`${API_BASE_URL}/chat`, {
          message: message
        });
        
        this.messages.push({
          sender: 'bot',
          content: response.data.reply
        });
      } catch (err) {
        this.error = '请求失败，请检查后端是否启动';
      } finally {
        this.isLoading = false;
      }
    }
  }
};
</script>

<style>
* {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  background-color: #f5f5f5;
}

.app-container {
  width: 100vw;
  height: 100vh;
}

.auth-container {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
}

.auth-box {
  background: white;
  padding: 30px;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
  width: 350px;
}

.auth-box h2 {
  text-align: center;
  margin-bottom: 20px;
  color: #333;
}

.form-group {
  margin-bottom: 15px;
}

.form-group input {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 5px;
  font-size: 14px;
}

.auth-box button {
  width: 100%;
  padding: 12px;
  background: #4CAF50;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 16px;
}

.auth-box button:disabled {
  background: #ccc;
}

.switch-mode {
  text-align: center;
  margin-top: 15px;
  color: #666;
}

.switch-mode a {
  color: #4CAF50;
  text-decoration: none;
}

.error-message {
  background: #ffebee;
  color: #c62828;
  padding: 10px;
  border-radius: 5px;
  margin-bottom: 15px;
  text-align: center;
}

.success-message {
  background: #e8f5e9;
  color: #2e7d32;
  padding: 10px;
  border-radius: 5px;
  margin-bottom: 15px;
  text-align: center;
}

.chat-container {
  display: flex;
  flex-direction: column;
  height: 100vh;
  max-width: 800px;
  margin: 0 auto;
  background: white;
}

.chat-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px 20px;
  background: #4CAF50;
  color: white;
  font-size: 16px;
}

.logout-btn {
  padding: 6px 15px;
  background: #f44336;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 14px;
}

.chat-messages {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
}

.message {
  max-width: 70%;
  padding: 10px 15px;
  border-radius: 10px;
  margin-bottom: 10px;
  word-wrap: break-word;
}

.user-message {
  background: #4CAF50;
  color: white;
  margin-left: auto;
}

.bot-message {
  background: #f1f1f1;
  color: #333;
}

.chat-input {
  display: flex;
  padding: 15px;
  border-top: 1px solid #ddd;
}

.chat-input input {
  flex: 1;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 5px;
  margin-right: 10px;
}

.chat-input button {
  padding: 10px 20px;
  background: #4CAF50;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
}

.chat-input button:disabled {
  background: #ccc;
}
</style>
