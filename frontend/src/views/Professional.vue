<template>
  <div class="professional-container">
    <div class="professional-header">
      <h1>{{ username }}'s Dashboard</h1>
      <div class="nav-buttons">
        <button @click="editProfile" class="edit-profile-btn me-md-2">Edit Profile</button>
        <button @click="logout" class="logout-btn">Logout</button>
      </div>
    </div>

    <!-- Pending Requests Section -->
    <div class="dashboard-section">
      <h2>Pending Requests</h2>
      <div class="requests-grid">
        <!-- {{ pendingRequests }} -->
        <div v-for="request in pendingRequests" 
             :key="request.request_id" 
             class="request-card">
          <h3>Service: {{ request.service_name }}</h3>
          <p>Customer: {{ request.customer_username }}</p>
          <p>Request Date: {{ formatDate(request.request_date) }}</p>
          <div class="action-buttons">
            <button @click="handleRequest(request.request_id, 'Accepted')" class="accept-btn">
              Accept
            </button>
            <button @click="handleRequest(request.request_id, 'Rejected')" class="reject-btn">
              Reject
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Accepted Requests Section -->
    <div class="dashboard-section">
      <h2>Active Requests</h2>
      <div class="requests-grid">
        <div v-for="request in acceptedRequests" 
             :key="request.request_id" 
             class="request-card">
          <h3>Service: {{ request.service_name }}</h3>
          <p>Customer: {{ request.customer_username }}</p>
          <p>Accepted Date: {{ formatDate(request.request_date) }}</p>
          <button @click="markComplete(request.request_id)" 
                  class="complete-btn">
            Mark as Complete
          </button>
        </div>
      </div>
    </div>

    <!-- Completed Requests Section -->
    <div class="dashboard-section">
      <h2>Completed Services</h2>
      <div class="requests-grid">
        <div v-for="request in completedRequests" :key="request.request_id" class="request-card">
          <!-- {{ request }} -->
          <h3>Service: {{ request.service_name }}</h3>
          <p>Customer: {{ request.customer_username }}</p>
          <p>Completion Date: {{ formatDate(request.completion_date) }}</p>
          <p v-if="request.rating !== 0" class="rating">Rating: {{ request.rating }}/5</p>
          <p class="feedback">{{ request.feedback || 'Payment Pending' }}</p>
        </div>
      </div>
    </div>

    <!-- Edit Profile Modal -->
    <div v-if="showEditProfile" class="modal">
      <div class="modal-content">
        <h3>Edit Profile</h3>
        <div class="form-group">
          <label>Full Name</label>
          <input v-model="profileData.full_name" type="text" class="form-input">
        </div>
        <div class="form-group">
          <label>Experience (Years)</label>
          <input v-model="profileData.experience" type="number" class="form-input">
        </div>
        <div class="form-group">
          <label>Address</label>
          <textarea v-model="profileData.address" class="form-input" rows="3"></textarea>
        </div>
        <div class="form-group">
          <label>Pincode</label>
          <input v-model="profileData.pincode" type="number" class="form-input">
        </div>
        <div class="button-group">
          <button @click="updateProfile" class="action-btn me-md-2">Save Changes</button>
          <button @click="closeEditProfile" class="action-btn cancel">Cancel</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import { professionalService } from '@/services/api';

export default {
  name: 'Professional',
  data() {
    return {
      username: this.$route.params.username,
      pendingRequests: [],
      acceptedRequests: [],
      completedRequests: [],
      showEditProfile: false,
      profileData: {
        full_name: '',
        experience: 0,
        address: '',
        pincode: ''
      }
    };
  },
  methods: {
    async fetchRequests() {
      try {
        const response = await professionalService.getRequests(this.username);
        this.pendingRequests = response.data.filter(req => req.acceptance == 'Pending');
        this.acceptedRequests = response.data.filter(req => 
            req.acceptance == 'Accepted' && req.work_status == 0
        );
        this.completedRequests = response.data.filter(req => req.work_status == 1);
      } catch (error) {
        console.error('Error fetching requests:', error);
      }
    },
    async handleRequest(requestId, action) {
      try {
        await professionalService.handleRequest(requestId, action);
        await this.fetchRequests();
      } catch (error) {
        console.error('Error handling request:', error);
      }
    },
    async markComplete(requestId) {
      try {
        // await axios.post(`/api/professional/request/${requestId}/complete`);
        await professionalService.markRequestComplete(requestId);
        await this.fetchRequests();
      } catch (error) {
        console.error('Error marking request complete:', error);
      }
    },

    formatDate(date) {
      if (!date) return 'N/A';
      return new Date(date).toLocaleDateString();
    },
    async editProfile() {
      try {
        const response = await professionalService.getProfile(this.username);
        this.profileData = response.data;
        this.showEditProfile = true;
      } catch (error) {
        console.error('Error fetching profile:', error);
      }
    },
    async updateProfile() {
      try {
        await professionalService.updateProfile(this.username, this.profileData);
        this.showEditProfile = false;
      } catch (error) {
        console.error('Error updating profile:', error);
      }
    },
    closeEditProfile() {
      this.showEditProfile = false;
    },
    logout() {
      localStorage.removeItem('token');
      localStorage.removeItem('username');
      this.$router.push('/');
    }
  },
  created() {
    this.fetchRequests();
  }
};
</script>

<style scoped>
.professional-container {
  min-height: 100vh;
  padding: 20px;
  background-color: #d4dcf5;
  color: #010528;
}

.professional-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
}

.nav-buttons {
  display: flex;
  gap: 10px;
}

.dashboard-section {
  background-color: #9aabe4;
  border-radius: 8px;
  padding: 20px;
  margin-bottom: 20px;
  box-shadow: 0 2px 10px rgba(97, 130, 205, 0.5);
}

.requests-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 20px;
  margin-top: 15px;
}

.request-card {
  background-color: #7d94e3;
  color: #f1f5e6;
  padding: 15px;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.action-buttons {
  display: flex;
  gap: 10px;
  margin-top: 15px;
}

button {
  padding: 8px 16px;
  border-radius: 4px;
  border: none;
  cursor: pointer;
  font-weight: bold;
  transition: background-color 0.3s;
}

.accept-btn {
  background-color: #4858cfe7;
  color: white;
}

.reject-btn {
  background-color: #a8504ad8;
  color: white;
}

.complete-btn {
  background-color: #2196F3;
  color: white;
  width: 100%;
}

.logout-btn, .edit-profile-btn {
  padding: 8px 16px;
  background-color: #273a8e;
  color: #EFE9D5;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

button:hover {
  opacity: 0.9;
}

h1 {
  color: #333;
}

h2 {
  color: #03012d;
  border-bottom: 2px solid #6883dd;
  padding-bottom: 10px;
}

h3 {
  margin: 0 0 10px 0;
}

p {
  margin: 5px 0;
}

.rating {
  font-weight: bold;
  color: #ffd700;
}

.feedback {
  font-style: italic;
  margin-top: 10px;
  padding: 10px;
  background-color: rgba(255, 255, 255, 0.1);
  border-radius: 4px;
}

.modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
}

.modal-content {
  background-color: #9aabe4;
  color: #03012d;
  padding: 20px;
  border-radius: 8px;
  width: 90%;
  max-width: 400px;
}

.form-group {
  margin-bottom: 15px;
}

.form-input {
  width: 100%;
  padding: 8px;
  margin-top: 5px;
  background-color: #7d94e3;
  border: 2px solid #6883dd;
  color: #f1f5e6;
  border-radius: 4px;
}
</style>
