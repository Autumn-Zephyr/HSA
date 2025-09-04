<template>
  <div class="login-container d-flex flex-column">
    <h1 class="landing-header">Welcome to Urbanসহায়তা</h1>
    <form @submit.prevent="handleLogin" class="login-form">
      <h2>Login</h2>
      <div class="form-group">
        <input
          v-model="username"
          type="text"
          placeholder="Username"
          required
        />
      </div>
      <div class="form-group">
        <input
          v-model="password"
          type="password"
          placeholder="Password"
          required
        />
      </div>
      <button type="submit">Login</button>
      <p v-if="error" class="error">{{ error }}</p>
      <div class="register-link">
        <router-link to="/register" class="btn-register">New User? Register here</router-link>
      </div>
    </form>
  </div>
</template>

<script>
import { authService } from '@/services/api';

export default {
  name: 'Login',
  data() {
    return {
      username: '',
      password: '',
      error: null
    };
  },
  methods: {
    async handleLogin() {
      try {
        const response = await authService.login(this.username, this.password);
        const { token, role } = response.data;
        // Store token in localStorage or Vuex store
        localStorage.setItem('token', token);
        // Redirect based on role
        if (role !== 'admin') {
          console.log('role', role);
          console.log('username', this.username);
          this.$router.push(`/${role}/${this.username}`);
          // this.$router.push(/ + role + / + this.username);
        }
        else {
          this.$router.push(`/${role}`);
        }

      } catch (err) {
        this.error = err.response?.data?.message || 'Login failed';
      }
    }
  }
};
</script>

<style scoped>

.landing-header {
  text-align: center;
  margin-bottom: 100px;
  color: #273a8e;
}

.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
  background-color: #d4dcf5;
}

.login-form {
  width: 300px;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgb(97, 130, 205);
  background-color: #9aabe4;
  color: #010528;
}

.form-group {
  margin-bottom: 15px;
  /* margin-right: 15px; */
}

input {
  width: 100%;
  padding: 8px;
  margin-top: 5px;
  border: 2px solid #6883dd;
  border-radius: 4px;
  background-color: #7d94e3;
  color: #f1f5e6;
}

input:focus {
  outline: none;
  border-color: #6883dd;
  background-color: #607ee0;
}

input::placeholder {
  color: #f1f5e6;
  opacity: 0.7;
}

button {
  width: 100%;
  padding: 10px;
  background-color: #273a8e;
  color: #f1f5e6;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.3s;
  font-weight: bold;
}

button:hover {
  background-color: #14277b;
}

.error {
  color: #ff6b6b;
  margin-top: 10px;
}

.register-link {
  margin-top: 15px;
  text-align: center;
}

.btn-register {
  color: #03012d;
  text-decoration: none;
  font-size: 0.9em;
  transition: color 0.3s;
}

.btn-register:hover {
  opacity: 0.7;
}
</style>
