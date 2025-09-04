<template>
    <div class="register-container">
        <form @submit.prevent="handleRegister" class="register-form">
            <h2>Register</h2>
            
            <div class="form-group">
                <input v-model="email" type="email" placeholder="Email" required />
            </div>

            <div class="form-group">
                <input v-model="full_name" type="full_name" placeholder="Full Name" required />
            </div>

            <div class="form-group">
                <input v-model="username" type="text" placeholder="Username" required />
            </div>

            <div class="form-group">
                <input v-model="password" type="password" placeholder="Password" required />
            </div>
            
            <div class="form-group">
                <input v-model="address" type="text" placeholder="Address" required />
            </div>

            <div class="form-group">
                <input v-model="pincode" type="text" placeholder="Pincode" required 
                    pattern="[0-9]{6}" title="Please enter a valid 6-digit pincode"/>
            </div>

            <div class="form-group">
                <select v-model="role" required @change="handleRoleChange">
                    <option value="">Select Role</option>
                    <option value="professional">Professional</option>
                    <option value="customer">Customer</option>
                </select>
            </div>

            <template v-if="role === 'professional'">
                <div class="form-group">
                <select v-model="service" required>
                    <option value="">Select Service</option>
                    <option v-for="service in services" 
                            :key="service.service_name" 
                            :value="service.service_name">
                    {{ service.service_name }}
                    </option>
                </select>
                </div>
                <div class="form-group">
                    <input type="number" v-model="experience" 
                        placeholder="Years of Experience" required />
                </div>
                <!-- <div class="form-group">
                    <label for="resume">Upload CV (PDF only)</label>
                    <input type="file" id="resume" 
                        @change="handleFileUpload" 
                        accept=".pdf" />
                </div> -->
            </template>

            <button type="submit">Register</button>
            <p v-if="error" class="error">{{ error }}</p>
            <div class="login-link">
                <router-link to="/" class="btn-login">Back to Login</router-link>
            </div>
        </form>
    </div>
</template>

<script>
import { authService } from '@/services/api';

export default {
  name: 'Register',
  data() {
    return {
      email: '',
      full_name: '',
      username: '',
      password: '',
      role: '',
      address: '',
      pincode: '',
      service: '',
      experience: '',
      resume: null,
      services: [],
      error: null
    };
  },
  methods: {
    async handleRoleChange() {
      if (this.role === 'professional') {
        try {
          const response = await authService.getServices();
          this.services = response.data;
        } catch (err) {
          this.error = 'Failed to load services';
        }
      }
    },
    handleFileUpload(event) {
      const file = event.target.files[0];
      if (file && file.type === 'application/pdf') {
        this.resume = file;
      } else {
        this.error = 'Please upload a PDF file';
        event.target.value = '';
      }
    },
    async handleRegister() {
      try {
        const formData = new FormData();
        // const formData = {
        //   "email": this.email,
        //   "full_name": this.full_name,
        //   "username": this.username,
        //   "password": this.password,
        //   "role": this.role,
        //   "address": this.address,
        //   "pincode": this.pincode
        // }
        formData.append('email', this.email);
        formData.append('full_name', this.full_name);
        formData.append('username', this.username);
        formData.append('password', this.password);
        formData.append('role', this.role);
        formData.append('address', this.address);
        formData.append('pincode', this.pincode);
        console.log('Submitting data:', Object.fromEntries(formData));


        if (this.role === 'professional') {
          // formData["service_name"] = this.service;
          // formData["experience"] = this.experience;
          formData.append('service_name', this.service);
          formData.append('experience', this.experience);
          // formData.append('file', this.resume);
          console.log('Submitting data:', Object.fromEntries(formData));

        }
        console.log('Submitting data:', Object.fromEntries(formData));

        await authService.register(formData);
        this.$router.push('/');
      } catch (err) {
        this.error = err.response?.data?.message || 'Registration failed';
      }
    }
  }
};
</script>

<style scoped>
.register-container {
  display: flex;
  justify-content: center;
  /* align-items: center; */
  height: 130vh;
  background-color: #d4dcf5;
}

.register-form {
  width: 300px;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgb(97, 130, 205);
  background-color: #9aabe4;
  color: #010528;
  margin-top: 60px;
  margin-bottom: auto;
}

.form-group {
  margin-bottom: 15px;
  margin-right: 15px;
}

input, select {
  width: 100%;
  padding: 8px;
  margin-top: 5px;
  border: 2px solid #6883dd;
  border-radius: 4px;
  background-color: #7d94e3;
  color: #f1f5e6;
}

input:focus, select:focus {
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

label {
  color: #333a2f;
  display: block;
  margin-bottom: 5px;
}

input[type="file"] {
  border: none;
  padding: 5px 0;
}

input[type="file"]::-webkit-file-upload-button {
  background-color: #273a8e;
  color: #f1f5e6;
  border: none;
  padding: 8px 16px;
  border-radius: 4px;
  cursor: pointer;
}

input[type="file"]::-webkit-file-upload-button:hover {
  background-color: #71BBB2;
  color: #27445D;
}

.login-link {
  margin-top: 15px;
  text-align: center;
}

.btn-login {
  color: #03012d;
  text-decoration: none;
  font-size: 0.9em;
  transition: color 0.3s;
}

.btn-login:hover {
  color: #497D74;
}
</style>
