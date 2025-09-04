showEditProfilerequest<template>
  <div v-if="$route.path === `/customer/${username}`" class="customer-container">
    <div class="customer-header">
      <h1>{{ username }}'s Dashboard</h1>
      <div>
        <button @click="editProfile" class="edit-profile-btn me-md-2">Edit Profile</button> 
        <!-- <router-link :to="`/customer/${username}/statistics`"  class="stats-btn me-md-2">
          Statistics
        </router-link> -->
        <button @click="viewStatistics" class="stats-btn me-md-2">Statistics</button>
        <button @click="logout" class="logout-btn">Logout</button>
      </div>
    </div>


    <div class="dashboard-section">
      <div class="search-container">
        <div class="search-box">
          <input 
            v-model="searchQuery" 
            type="text" 
            placeholder="Search services..."
            class="search-input"
            @input="handleSearch"
          >
        </div>
        <div class="search-filters">
          <label class="filter-label">
            <input 
              type="checkbox" 
              v-model="searchFilters.serviceName"
              @change="handleSearch"
            > Service Name
          </label>
          <label class="filter-label">
            <input 
              type="checkbox" 
              v-model="searchFilters.priceRange"
              @change="handleSearch"
            > Price Range
          </label>
        </div>
        
        <!-- Price Range Inputs (show when price filter is selected) -->
        <div v-if="searchFilters.priceRange" class="price-range">
          <input 
            type="number" 
            v-model="priceRange.min" 
            placeholder="Min Price"
            class="price-input"
            @input="handleSearch"
          >
          <input 
            type="number" 
            v-model="priceRange.max" 
            placeholder="Max Price"
            class="price-input"
            @input="handleSearch"
          >
        </div>
      </div>

      <!-- Search Results -->
      <div v-if="searchResults.length > 0" class="search-results">
        <div class="services-grid">
          <div v-for="service in searchResults" 
              :key="service.service_id" 
              class="service-card">
            <h3>{{ service.service_name }}</h3>
            <p>{{ service.description }}</p>
            <p class="price">₹{{ service.base_price }}</p>
            <p>Duration: {{ service.time_required }}h</p>
            <button @click="requestServices(service)" 
                    class="request-btn">
              Request Service
            </button>
          </div>
        </div>
      </div>
    </div>


    <!-- Available Services Section -->
    <div class="dashboard-section">
      <h2>Available Services</h2>
      <div class="services-grid">
        <div v-for="service in availableServices" 
             :key="service.service_id" 
             class="service-card">
          <h3>{{ service.service_name }}</h3>
          <p>{{ service.description }}</p>
          <p class="price">₹{{ service.base_price }}</p>
          <p>Duration: {{ service.time_required }}h</p>
          <button @click="requestServices(service)" 
                  class="request-btn">
            Request Service
          </button>
        </div>
      </div>
    </div>

    <!-- Active Requests Section -->
    <div class="dashboard-section">
      <h2>Current Requests</h2>
      <div class="table-container">
        <table>
          <thead>
            <tr>
              <th>Service</th>
              <th>Professional</th>
              <th>Requested Date</th>
              <th>Status</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="request in activeRequests" 
                :key="request.request_id">
              <td>{{ request.service_name }}</td>
              <td>{{ request.professional_username }}</td>
              <td>{{ formatDate(request.request_date) }}</td>
              <td>{{ getStatusText(request) }}</td>
              <td>
                <button v-if="request.work_status == 1 && request.payment_status == 0"
                        @click="showPaymentModal(request)"
                        class="action-btn pay">
                  Pay & Rate
                </button>
                <button v-if="request.acceptance == 'Pending'" @click="editRequest(request)" class="action-btn edit">
                  Edit 
                </button>
                <button v-if="request.acceptance === 'Pending'" @click="deleteRequest(request)" class="action-btn delete">
                    Delete
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- Past Services Section -->
    <div class="dashboard-section">
      <h2>Service History</h2>
      <div class="table-container">
        <table>
          <thead>
            <tr>
              <th>Service</th>
              <th>Professional</th>
              <th>Date of Service</th>
              <th>Rating</th>
              <th>Feedback</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="service in completedServices" 
                :key="service.request_id"> 
              <td>{{ service.service_name }}</td>
              <td>{{ service.professional_username }}</td>
              <td>{{ formatDate(service.completion_date) }}</td>
              <td>{{ service.rating }}</td>
              <td>{{ service.feedback }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- Payment Modal -->
    <div v-if="showPayment" class="modal">
      <div class="modal-content">
        <h3>Rate and Pay</h3>
        <div class="rating">
          <span v-for="n in 5" 
                :key="n"
                @click="setRating(n)"
                :class="{ active: n <= rating }">★</span>
        </div>
        <textarea v-model="feedback" 
                  placeholder="Your feedback"
                  rows="4"></textarea>
        <div class="button-group">
          <button @click="submitPayment" 
                  class="action-btn pay">Submit</button>
          <button @click="closeModal" 
                  class="action-btn cancel">Cancel</button>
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
          <label>Address</label>
          <textarea v-model="profileData.address" class="form-input" rows="3"></textarea>
        </div>
        <div class="form-group">
          <label>Pincode</label>
          <input v-model="profileData.pincode" type="number" class="form-input">
        </div>
        <div class="button-group">
          <button @click="updateProfile" class="action-btn">Save Changes</button>
          <button @click="closeEditProfile" class="action-btn cancel">Cancel</button>
        </div>
      </div>
    </div>

    <!-- Request Modal -->
    <div v-if="showRequestModal" class="modal">
      <div class="modal-content">
        <h3>Request Service</h3>
        <div class="form-group">
          <label>Select Professional</label>
          <select v-model="requestData.professional_username" class="form-input" @change="updateProfessionalDetails">
            <option value="">Choose a professional</option>
            <option v-for="prof in availableProfessionals" 
                    :key="prof.username" 
                    :value="prof.username">
              {{ prof.full_name }} (Rating: {{ prof.rating || 'N/A' }})
            </option>
          </select>
        </div>

        <!-- Professional Details -->
        <div v-if="selectedProfessional" class="professional-details">
          <p><strong>Address:</strong> {{ selectedProfessional.address }}</p>
          <p><strong>Experience:</strong> {{ selectedProfessional.experience }} years</p>
          <p><strong>Rating:</strong> {{ selectedProfessional.rating || 'N/A' }}</p>
        </div>

        <div class="form-group">
          <label>Select Date</label>
          <input type="date" 
                v-model="requestData.request_date" 
                class="form-input"
                :min="minDate">
        </div>

        <div class="button-group">
          <button @click="submitServiceRequest" 
                  class="action-btn"
                  :disabled="!isValidRequest">
            Confirm Request
          </button>
          <button @click="closeRequestModal" 
                  class="action-btn cancel">
            Cancel
          </button>
        </div>

      </div>
    </div>

    <!-- Edit Service Modal -->
    <div v-if="showEditModal" class="modal">
        <div class="modal-content">
            <h3>Edit Request</h3>
            <div class="form-group">
                <label>Update Service Date</label>
                <input type="date" 
                      v-model="editRequestData.request_date" 
                      class="form-input"
                      :min="minDate">
            </div>
            <div class="button-group">
                <button @click="submitEditRequest" 
                        class="action-btn edit"
                        :disabled="!editRequestData.request_date">
                    Update Request
                </button>
                <button @click="closeEditModal" 
                        class="action-btn cancel">
                    Cancel
                </button>
            </div>
        </div>
    </div>
  </div>

  <router-view></router-view>

</template>

<script>
import { customerService } from '@/services/api';

export default {
  name: 'Customer',
  data() {
    return {
      availableServices: [],
      activeRequests: [],
      completedServices: [],
      showPayment: false,
      selectedRequest: null,
      rating: 0,
      feedback: '',
      username: this.$route.params.username,
      showEditProfile: false,
      showRequestModal: false,
      showEditModal: false,
      requestData: {
          professional_username: '',
          request_date: '',
          service_id: null,
          service_name: '',
          customer_username: ''
      },
      profileData: {
        full_name: '',
        address: '',
        pincode: '',
        availableProfessionals: [],
        selectedProfessional: null,
      },
      editRequestData: {
        request_id: null,
        request_date: '',
        professional_username: ''
      },
      searchQuery: '',
      searchResults: [],
      searchFilters: {
        serviceName: true,
        priceRange: false
      },
      priceRange: {
        min: '',
        max: ''
      }
    }
  },

  computed: {
    minDate() {
      const today = new Date();
      return today.toISOString().split('T')[0];
    },
    isValidRequest() {
      return this.requestData.professional_username && 
            this.requestData.request_date;
    }
  },

  async created() {
    await this.loadData();
  },
  methods: {
    async loadData() {
      try {
        const [services, requests] = await Promise.all([
          customerService.getAvailableServices(),
          customerService.getMyRequests(this.username)
        ]);
        
        this.availableServices = services.data;
        // console.log(this.availableServices)
        this.activeRequests = requests.data.filter(r => !r.payment_status);
        this.completedServices = requests.data.filter(r => r.payment_status);
        // console.log(this.completedServices[0])
      } catch (error) {
        console.error('Error loading data:', error);
      }
    },
    getStatusText(request) {
      if (request.acceptance == 'Pending') return 'Pending Acceptance';
      if (request.acceptance == 'Rejected') return 'Request Rejected';
      if (request.work_status == 0) return 'Work in Progress';
      console.log(request.payment_status ==  0)
      if (request.payment_status == 0) return 'Pending Payment';
      return 'Completed';
    },
    async editRequest(request) {
        try {
            // console.log(request)
            const formattedDate = request.request_date ? 
                new Date(request.request_date).toISOString().split('T')[0] : '';
                
            this.editRequestData = {
                request_id: request.request_id,
                request_date: formattedDate,
                professional_username: request.professional_username,
                // customer_username: this.username
            };
            console.log(this.editRequestData)
            this.showEditModal = true;
            // console.log(this.showEditModal)
        } catch (error) {
            console.error('Error showing edit modal:', error);
        }
    },

    async submitEditRequest() {
        try {
            console.log("value")
            await customerService.updateRequest(
                this.editRequestData.request_id,
                this.editRequestData
            );
            // this.closeEditModal();
            // await this.loadData();
            this.showEditModal = false;
            await this.loadData();
            // window.location.reload()
        } catch (error) {
            console.error('Error updating request:', error);
        }
    },

    async deleteRequest(request) {
        if (confirm('Are you sure you want to delete this request?')) {
            try {
                await customerService.deleteRequest(request.request_id);
                await this.loadData(); // Refresh the list
                // Optional: Show success message
            } catch (error) {
                console.error('Error deleting request:', error);
                // Optional: Show error message
            }
        }
    },

    closeEditModal() {
        this.showEditModal = false;
        this.editRequestData = {
            request_id: null,
            request_date: '',
            professional_username: ''
        };
    },
    showPaymentModal(request) {
      this.selectedRequest = request;
      this.showPayment = true;
      // window.location.reload()
    },
    async submitPayment() {
      if (!this.rating) return;
      
      try {
        await customerService.markPayment(this.selectedRequest.request_id, {
          rating: this.rating,
          feedback: this.feedback
        });
        // this.closeModal();
        // await this.loadData();
        this.showPayment = false;
        window.location.reload()
      } catch (error) {
        console.error('Error submitting payment:', error);
      }
    },
    closeModal() {
      this.showPayment = false;
      this.selectedRequest = null;
      this.rating = 0;
      this.feedback = '';
    },
    setRating(value) {
      this.rating = value;
    },
    formatDate(date) {
      if (!date) return 'N/A';
      return new Date(date).toLocaleDateString();
    },
    logout() {
      localStorage.removeItem('token');
      this.$router.push('/');
    },
    async editProfile() {
      try {
        const response =  await customerService.getProfile(this.username);
        this.profileData = {
            full_name: response.data.full_name,
            address: response.data.address,
            pincode: response.data.pincode
        };
        this.showEditProfile = true;
      } catch (error) {
        console.error('Error fetching profile:', error);
      }
    },
    async updateProfile() {
      try {
        await customerService.updateProfile(this.username, this.profileData);
        this.showEditProfile = false;
        // Optional: Show success message
      } catch (error) {
        console.error('Error updating profile:', error);
      }
    },
    closeEditProfile() {
      this.showEditProfile = false;
    },

    async requestServices(service) {
      console.log("Ret")
      this.requestData = {
        service_id: service.service_id,
        service_name: service.service_name,
        customer_username: this.username,
        professional_username: '',
        request_date: ''
      //   const today = new Date();
      // return today.toISOString().split('T')[0];
      };
      try {
        console.log(this.requestData)
        const response = await customerService.getProfessionals(service.service_name);
        this.availableProfessionals = response.data;
        console.log(this.showRequestModal)
        this.showRequestModal = true;
        console.log(this.showRequestModal)
      } catch (error) {
        console.error('Error fetching professionals:', error);
      }
    },

    updateProfessionalDetails() {
      this.selectedProfessional = this.availableProfessionals.find(
        prof => prof.username === this.requestData.professional_username
      );
    },


    async submitServiceRequest() {
      console.log("ret")
      try {
        // this.requestData.professional_username = this.selectedProfessional.username;
        await customerService.submitServiceRequest(this.requestData);
        this.showRequestModal = false;
        // this.closeRequestModal();
        await this.loadData();
      } catch (error) {
        console.error('Error submitting request:', error);
      }
    },

    closeRequestModal() {
      this.showRequestModal = false;
      this.selectedProfessional = null;
      this.requestData = {
        professional_username: '',
        request_date: '',
        service_id: null,
        service_name: '',
        customer_username: ''
      };
    },
    handleSearch() {
        // If no filters are selected, show no results
        if (!this.searchFilters.serviceName && !this.searchFilters.priceRange) {
            this.searchResults = [];
            return;
        }

        // Start with all available services
        let results = [...this.availableServices];

        // Apply service name filter
        if (this.searchFilters.serviceName) {
            if (this.searchQuery.trim()) {
                const query = this.searchQuery.toLowerCase();
                results = results.filter(service => 
                    service.service_name.toLowerCase().includes(query) ||
                    service.description.toLowerCase().includes(query)
                );
            } else {
                // If service name filter is checked but no query, show no results
                results = [];
            }
        }

        // Apply price range filter
        if (this.searchFilters.priceRange) {
            if (this.priceRange.min || this.priceRange.max) {
                results = results.filter(service => {
                    const price = service.base_price;
                    const minCheck = !this.priceRange.min || price >= Number(this.priceRange.min);
                    const maxCheck = !this.priceRange.max || price <= Number(this.priceRange.max);
                    return minCheck && maxCheck;
                });
            } else {
                // If price filter is checked but no range specified, show no results
                results = [];
            }
        }

        this.searchResults = results;
    },
    viewStatistics() {
        this.$router.push(`/customer/${this.username}/statistics`);
    }
  }
}
</script>

<style scoped>
.customer-container {
  min-height: 100vh;
  padding: 20px;
  background-color: #d4dcf5;
  color: #010528;
}

.customer-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
}

.dashboard-section {
  background-color: #9aabe4;
  color: #03012d;
  border-radius: 8px;
  padding: 20px;
  margin-bottom: 20px;
  box-shadow: 0 2px 10px rgb(97, 130, 205);
}

.services-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-top: 20px;
}

.service-card {
  background-color: #7d94e3;
  color: #f1f5e6;
  padding: 15px;
  border-radius: 8px;
  text-align: center;
  border: 2px solid #6883dd;
}

.price {
  font-size: 1.2em;
  color: #1F7D53;
  margin: 10px 0;
}

.request-btn {
  background-color: #273a8e;
  color: #f1f5e6;
  border: none;
  padding: 8px 16px;
  border-radius: 4px;
  cursor: pointer;
}

.request-btn:hover {
  background-color: #14277b;
}

.table-container {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 10px;
  color: #333a2f;
}

th, td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #7886C7;
}

th {
  background-color: #273a8e;
  color: #f1f5e6;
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

.rating {
  font-size: 24px;
  color: #71BBB2;
  cursor: pointer;
  margin: 15px 0;
}

.rating span {
  color: #768be7;
}

.rating span.active {
  color: #020b34;
}

textarea {
  width: 100%;
  padding: 8px;
  margin: 10px 0;
  background-color: #7d94e3;
  border: 2px solid #6883dd;
  color: #f1f5e6;
  border-radius: 4px;
}

.button-group {
  display: flex;
  gap: 10px;
  margin-top: 15px;
}

.action-btn {
  padding: 6px 12px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  background-color: #273a8e;
  color: #f1f5e6;
}

.action-btn:hover {
  background-color: #14277b;
}

.pay {
  background-color: #497D74;
  color: #EFE9D5;
}

.edit {
  background-color: #5668b8ef;
  color: #EFE9D5;
}

.cancel {
  background-color: #A9B5DF;
  color: #27445D;
}

.logout-btn, .edit-profile-btn, .stats-btn {
  padding: 8px 16px;
  background-color: #273a8e;
  color: #EFE9D5;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

button:hover {
  background-color: #14277b;
  color: rgb(255, 255, 255);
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

.form-input::placeholder {
  color: #b4c0e9;
}

label {
  display: block;
  margin-bottom: 5px;
  color: #03012d;
  font-weight: bold;
}

.professional-details {
  background-color: #7d94e3;
  padding: 15px;
  border-radius: 4px;
  margin: 10px 0;
  color: #f1f5e6;
}

select.form-input {
  appearance: none;
  padding-right: 30px;
  background-image: url("data:image/svg+xml;charset=UTF-8,%3csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3e%3cpolyline points='6 9 12 15 18 9'%3e%3c/polyline%3e%3c/svg%3e");
  background-repeat: no-repeat;
  background-position: right 10px center;
  background-size: 1em;
}

input[type="date"].form-input {
  appearance: none;
  padding-right: 30px;
}

.delete {
    background-color: #c4545fe7;
    color: #ffffff;
    margin-left: 5px;
}

.delete:hover {
    background-color: #761e27;
}

.search-container {
  margin-bottom: 20px;
  background-color: #9aabe4;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgb(97, 130, 205);
}

.search-box {
  margin-bottom: 10px;
}

.search-input {
  width: 100%;
  padding: 12px;
  border: 2px solid #6883dd;
  border-radius: 4px;
  background-color: #7d94e3;
  color: #f1f5e6;
  font-size: 16px;
}

.search-input::placeholder {
  color: #eceef4dd;
}

.search-filters {
  display: flex;
  gap: 20px;
  margin: 10px 0;
}

.filter-label {
  display: flex;
  align-items: center;
  gap: 5px;
  color: #03012d;
  cursor: pointer;
}

.price-range {
  display: flex;
  gap: 10px;
  margin-top: 10px;
}

.price-input {
  flex: 1;
  padding: 8px;
  border: 2px solid #6883dd;
  border-radius: 4px;
  background-color: #7d94e3;
  color: #f1f5e6;
}

</style>
