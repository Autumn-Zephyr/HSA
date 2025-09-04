<template>
    <div v-if="$route.name === 'admin'" class="admin-container">
        <div class="admin-header">
            <h1>Admin Dashboard</h1>
            <!-- <button @click="logout" class="logout-btn">Logout</button> -->
            <div class="header-buttons">
                <button @click="downloadCSV" class="csv-btn me-md-2">Download CSV</button>
                <button @click="viewStatistics" class="stats-btn me-md-2">Statistics</button>
                <button @click="logout" class="logout-btn">Logout</button>
            </div>
        </div>

        <!-- Search Section -->
        <div class="dashboard-section">
            <div class="search-container">
                <div class="search-box">
                    <input 
                        v-model="searchQuery" 
                        type="text" 
                        placeholder="Search by name or username..."
                        class="search-input"
                        @input="handleSearch"
                    >
                </div>
                <div class="search-filters">
                    <label class="filter-label">
                        <input 
                            type="checkbox" 
                            v-model="searchFilters.customers"
                            @change="handleSearch"
                        > Customers
                    </label>
                    <label class="filter-label">
                        <input 
                            type="checkbox" 
                            v-model="searchFilters.professionals"
                            @change="handleSearch"
                        > Professionals
                    </label>
                </div>
            </div>

            <!-- Search Results -->
            <div v-if="searchResults.length > 0" class="search-results">
                <h3>Search Results</h3>
                <div class="table-container">
                    <table>
                        <thead>
                            <tr>
                                <th>Type</th>
                                <th>Username</th>
                                <th>Full Name</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="user in searchResults" :key="user.username">
                                <td>{{ user.type }}</td>
                                <td>{{ user.username }}</td>
                                <td>{{ user.full_name }}</td>
                                <td>
                                    <button 
                                        @click="toggleFlag(user)"
                                        :class="['action-btn', user.flag ? 'flagged' : 'flag']"
                                    >
                                        {{ user.flag ? 'Unflag' : 'Flag' }}
                                    </button>
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </div>

        <div class="dashboard-layout">
        <!-- Services Management Section - Full Width -->
        <div class="dashboard-section full-width">
            <h2>Services Management</h2>
            <div class="service-form">
            <h3>{{ editingService ? 'Edit Service' : 'Add New Service' }}</h3>
            <div class="form-group">
                <input v-model="newService.service_name" 
                    type="text" 
                    placeholder="Service Name"
                    :disabled="editingService"
                    required />
            </div>
            <div class="form-group">
                <input v-model="newService.description" 
                    type="text" 
                    placeholder="Description" 
                    required />
            </div>
            <div class="form-group">
                <input v-model="newService.base_price" 
                    type="number" 
                    placeholder="Base Price" 
                    required />
            </div>
            <div class="form-group">
                <input v-model="newService.time_required" 
                    type="number" 
                    placeholder="Time Required (hours)" 
                    required />
            </div>
            <div class="button-group">
                <button @click="handleServiceSubmit" 
                        class="action-btn verify">
                {{ editingService ? 'Update' : 'Add' }} Service
                </button>
                <button v-if="editingService" 
                        @click="cancelEdit" 
                        class="action-btn flag">
                Cancel
                </button>
            </div>
            </div>

            <div class="table-container">
            <table>
                <thead>
                <tr>
                    <th>Service Name</th>
                    <th>Service Description</th>
                    <th>Base Price</th>
                    <th>Time Required</th>
                    <th>Actions</th>
                </tr>
                </thead>
                <tbody>
                <tr v-for="service in services" :key="service.service_id">
                    <td>{{ service.service_name }}</td>
                    <td>{{ service.description }}</td>
                    <td>₹{{ service.base_price }}</td>
                    <td>{{ service.time_required }}h</td>
                    <td>
                    <button @click="editService(service)" 
                            class="action-btn download">
                        Edit
                    </button>
                    <button @click="deleteService(service.service_name)" 
                            class="action-btn flagged">
                        Delete
                    </button>
                    </td>
                </tr>
                </tbody>
            </table>
            </div>
        </div>

        <!-- Professional Requests Section - Full Width -->
        <div class="dashboard-section full-width">
            <h2>New Professional Requests</h2>
            <div class="table-container">
            <table>
                <thead>
                <tr>
                    <th>Username</th>
                    <th>Service</th>
                    <th>Experience</th>
                    <th>Actions</th>
                </tr>
                </thead>
                <tbody>
                <tr v-for="prof in pendingProfessionals" :key="prof.username">
                    <td>{{ prof.username }}</td>
                    <td>{{ prof.service_name }}</td>
                    <td>{{ prof.experience }} years</td>
                    <td>
                    <button @click="verifyProfessional(prof.username)" class="action-btn verify me-md-2">
                        Verify
                    </button>
                    <button @click="viewProfessionalDetails(prof)" class="action-btn download">
                        View Details
                    </button>
                  </td>
                </tr>
                </tbody>
            </table>
            </div>
        </div>

        <!-- Users Section - Two Columns -->
        <div class="users-grid">
            <!-- Active Professionals Section -->
            <div class="dashboard-section">
            <h2>Active Professionals</h2>
            <div class="table-container">
                <table>
                <thead>
                    <tr>
                    <th>Username</th>
                    <th>Service</th>
                    <th>Rating</th>
                    <th>Actions</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="prof in activeProfessionals" :key="prof.username">
                    <td>{{ prof.username }}</td>
                    <td>{{ prof.service_name }}</td>
                    <td>{{ prof.rating || 'N/A' }}</td>
                    <td>
                        <button 
                        @click="flagUser(prof.username)" 
                        :class="['action-btn', prof.flag ? 'flagged' : 'flag']"
                        >
                        {{ prof.flag ? 'Unflag' : 'Flag' }}
                        </button>
                    </td>
                    </tr>
                </tbody>
                </table>
            </div>
            </div>

            <!-- Customers Section -->
            <div class="dashboard-section">
            <h2>Customers</h2>
            <div class="table-container">
                <table>
                <thead>
                    <tr>
                    <th>Username</th>
                    <th>Total Requests</th>
                    <th>Actions</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="customer in customers" :key="customer.username">
                    <td>{{ customer.username }}</td>
                    <td>{{ customer.total_requests || 0 }}</td>
                    <td>
                        <button 
                        @click="flagUser(customer.username)" 
                        :class="['action-btn', customer.flag ? 'flagged' : 'flag']"
                        >
                        {{ customer.flag ? 'Unflag' : 'Flag' }}
                        </button>
                    </td>
                    </tr>
                </tbody>
                </table>
            </div>
            </div>
        </div>
        </div>
    </div>

    <div v-if="showModal" class="modal-overlay" @click="closeModal">
        <div class="modal-content" @click.stop>
            <div class="modal-header">
                <h2>Professional Details</h2>
                <button class="close-btn" @click="closeModal">&times;</button>
            </div>
            <div class="modal-body" v-if="selectedProfessional">
                <div class="detail-row">
                    <strong>Username:</strong>
                    <span>{{ selectedProfessional.username }}</span>
                </div>
                <div class="detail-row">
                    <strong>Full Name:</strong>
                    <span>{{ selectedProfessional.full_name }}</span>
                </div>
                <!-- <div class="detail-row">
                    <strong>Email:</strong>
                    <span>{{ selectedProfessional.email }}</span>
                </div> -->
                <div class="detail-row">
                    <strong>Service:</strong>
                    <span>{{ selectedProfessional.service_name }}</span>
                </div>
                <div class="detail-row">
                    <strong>Experience:</strong>
                    <span>{{ selectedProfessional.experience }} years</span>
                </div>
                <div class="detail-row">
                    <strong>Address:</strong>
                    <span>{{ selectedProfessional.address }}</span>
                </div>
                <div class="detail-row">
                    <strong>Pincode:</strong>
                    <span>{{ selectedProfessional.pincode }}</span>
                </div>
                <!-- <div class="detail-row" v-if="selectedProfessional.resume">
                    <strong>Resume:</strong>
                    <a :href="selectedProfessional.resume" target="_blank" class="resume-link">View Resume</a>
                </div> -->
            </div>
        </div>
    </div>

    <router-view></router-view>

</template>

<script>
import { adminService } from '@/services/api';
// import { axios } from 'axios';

// const API_URL = 'http://localhost:5000';


export default {
  name: 'Admin',
  data() {
    return {
      pendingProfessionals: [],
      activeProfessionals: [],
      customers: [],
      services: [],
      newService: {
        service_name: '',
        description: '',
        base_price: '',
        time_required: ''
      },
      editingService: false,
      searchQuery: '',
      searchFilters: {
        customers: true,
        professionals: true
      },
      searchResults: [],
      allCustomers: [],
      allProfessionals: [],
      showModal: false,
      selectedProfessional: null,
    }
  },
  async created() {
    await this.loadData();
    this.loadAllUsers();
  },
  methods: {
    async loadData() {
      try {
        const [services, pendingReq, activeProf, customers] = await Promise.all([
          adminService.getAllServices(),
          adminService.getProfessionalRequests(),
          adminService.getProfessionals(),
          adminService.getCustomers(),
        ]);
        this.services = services.data;
        console.log(this.services)
        this.pendingProfessionals = pendingReq.data;
        this.activeProfessionals = activeProf.data;
        this.customers = customers.data;
        
      } catch (error) {
        console.error('Error loading data:', error);
      }
    },

    async viewProfessionalDetails(professional) {
        try {
            const response = await adminService.getProfessionalDetails(professional.username);
            this.selectedProfessional = response.data;
            this.showModal = true;
            console.log('Modal should show:', this.showModal); // Debug log
            console.log('Professional details:', this.selectedProfessional); // Debug log
        } catch (error) {
            console.error('Error fetching professional details:', error);
        }
    },
    
    closeModal() {
        this.showModal = false;
        this.selectedProfessional = null;
    },

    async downloadCSV() {
        const response = await adminService.downloadCSV();
    },



    async verifyProfessional(username) {
      try {
        await adminService.verifyProfessional(username);
        await this.loadData();
      } catch (error) {
        console.error('Error verifying professional:', error);
      }
    },
    async flagUser(username) {
      try {
        await adminService.flagUser(username);
        await this.loadData();
        window.location.reload()
      } catch (error) {
        console.error('Error flagging user:', error);
      }
    },
    // async downloadCV(username) {
    //   try {
    //     const response = await adminService.downloadCV(username);
    //     const url = window.URL.createObjectURL(new Blob([response.data]));
    //     const link = document.createElement('a');
    //     link.href = url;
    //     link.setAttribute('download', `${username}_cv.pdf`);
    //     document.body.appendChild(link);
    //     link.click();
    //     link.remove();
    //   } catch (error) {
    //     console.error('Error downloading CV:', error);
    //   }
    // },
    async handleServiceSubmit() {
      try {
        if (this.editingService) {
          await adminService.updateService(
            this.newService.service_name,
            this.newService
          );
        } else {
          await adminService.addService(this.newService);
        }
        this.resetServiceForm();
        await this.loadData();
      } catch (error) {
        console.error('Error managing service:', error);
      }
    },
    editService(service) {
      this.editingService = true;
      this.newService = { ...service };
    },
    async deleteService(serviceName) {
      if (confirm('Are you sure you want to delete this service?')) {
        try {
          await adminService.deleteService(serviceName);
          await this.loadData();
        } catch (error) {
          console.error('Error deleting service:', error);
        }
      }
    },
    cancelEdit() {
      this.resetServiceForm();
    },
    resetServiceForm() {
      this.editingService = false;
      this.newService = {
        service_name: '',
        description: '',
        base_price: '',
        time_required: ''
      };
    },
    viewStatistics() {
        this.$router.push('/admin/statistics');
        // this.$router.push({ name: 'admin-statistics' });
    },
    logout() {
      localStorage.removeItem('token');
      this.$router.push('/');
    },
    async loadAllUsers() {
      try {
        const [customers, professionals] = await Promise.all([
          adminService.getCustomers(),
          adminService.getProfessionals()
        ]);
        this.allCustomers = customers.data;
        this.allProfessionals = professionals.data;
      } catch (error) {
        console.error('Error loading users:', error);
      }
    },
    handleSearch() {
      if (!this.searchQuery.trim()) {
        this.searchResults = [];
        return;
      }

      const query = this.searchQuery.toLowerCase();
      let results = [];

      if (this.searchFilters.customers) {
        const customerResults = this.allCustomers.filter(customer => 
          customer.username.toLowerCase().includes(query) ||
          customer.full_name.toLowerCase().includes(query)
        ).map(customer => ({
          ...customer,
          type: 'Customer'
        }));
        results = [...results, ...customerResults];
      }

      if (this.searchFilters.professionals) {
        const professionalResults = this.allProfessionals.filter(professional =>
          professional.username.toLowerCase().includes(query) ||
          professional.full_name.toLowerCase().includes(query)
        ).map(professional => ({
          ...professional,
          type: 'Professional'
        }));
        results = [...results, ...professionalResults];
      }

      this.searchResults = results;
    },
    async toggleFlag(user) {
      try {
        await adminService.flagUser(user.username);
        // Update the flag status locally
        user.flag = !user.flag;
        
        // Also update in the original lists
        const targetList = user.type === 'Customer' ? this.allCustomers : this.allProfessionals;
        const targetUser = targetList.find(u => u.username === user.username);
        if (targetUser) {
          targetUser.flag = user.flag;
        }
        window.location.reload()
      } catch (error) {
        console.error('Error flagging user:', error);
      }
    }
  }
}
</script>

<style scoped>
.admin-container {
  min-height: 100vh;
  padding: 10px;
  background-color: #d4dcf5;
  color: #010528;
}

.admin-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.dashboard-layout {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.full-width {
  width: 100%;
  margin-top: 20px;
}

.users-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20px;
}

@media (max-width: 768px) {
  .users-grid {
    grid-template-columns: 1fr;
  }
}

.dashboard-section {
  background-color: #ebeddf;
  color: #03012d;
  border-radius: 8px;
  padding: 20px;
  margin-bottom: 20px;
}

.table-container {
  overflow-x: auto;
  /* background: #020541; */
}

table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 10px;
}

th, td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #020541;
}

th {
  background-color: #01052a;
  color: #ebeddf;
}

.action-btn {
  padding: 6px 12px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  margin: 0 4px;
  font-size: 0.9em;
  background-color: #273a8e;
  color: #ebeddf;
}

.action-btn:hover {
  background-color: #284dbc;
  color: white;
  opacity: 0.9;
}

.verify {
  background-color: #273a8e;
  color: white;
}

.download {
  background-color: #00385ec9;
  color: #a4dcfa;
}

.flag {
  background-color: #1F7D53;
  color: #18230F;
}

.flagged {
  background-color: #760000b4;
  color: #edc892;
}

.logout-btn, .stats-btn, .csv-btn {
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
  /* color: #27445D; */
}

.service-form {
  background-color: #9aabe4;
  color: #f1f5e6;
  padding: 25px 20px;
  border-radius: 8px;
  margin-bottom: 25px;
  margin: auto;
  box-shadow: 0 2px 10px rgb(97, 130, 205);
}

.service-form h3 {
  margin-bottom: 20px;
  font-size: 1.5em; 
  text-align: center; 
  font-weight: bold;
  color: black;
}

.form-group {
  margin-bottom: 20px; /* Add more space between inputs */
}

.form-group input {
  padding: 12px 15px; /* Comfortable padding for better usability */
  font-size: 1em; /* Consistent font size */
  background-color: #7d94e3; /* Lighter background for inputs */
  border: 2px solid #6883dd; /* Slightly darker border for inputs */
  border-radius: 6px; /* Slight rounded edges */
  color: #f1f5e6; /* Light text color */
  transition: border-color 0.3s ease, background-color 0.3s ease; /* Smooth transition for hover/focus */
}

.form-group input:focus {
  border-color: #6883dd; /* Greenish border when input is focused */
  background-color: #607ee0; /* Slightly darker background on focus */
  outline: none; /* Remove the default focus outline */
}

.button-group {
  display: flex;
  gap: 10px;
  margin-top: 15px;
}

input, select {
  border: 1px solid #333a2f;
  background-color: #ebeddf;
  color: #333a2f;
}

input::placeholder {
  color: #333a2f;
  opacity: 0.7;
}

.search-container {
  margin-bottom: 20px;
}

.search-box {
  margin-bottom: 10px;
}

.search-input {
  width: 100%;
  padding: 10px;
  border: 2px solid #6883dd;
  border-radius: 4px;
  background-color: #7d94e3;
  color: #f1f5e6;
}

.search-input::placeholder {
  color: #ffffff;
}

.search-filters {
  display: flex;
  gap: 20px;
}

.filter-label {
  display: flex;
  align-items: center;
  gap: 5px;
  color: #03012d;
  cursor: pointer;
}

.search-results {
  margin-top: 20px;
}

.warning {
  background-color: #f44336;
}

.success {
  background-color: #4CAF50;
}


.modal-overlay {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background-color: rgba(0, 0, 0, 0.5);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 9999;
}

.modal-content {
    background-color: #ebeddf;
    padding: 0;
    border-radius: 8px;
    width: 90%;
    max-width: 500px;
    position: relative;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.modal-header {
    background-color: #01052a;
    color: #ebeddf;
    padding: 15px 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
}

.modal-body {
    padding: 20px;
}

.detail-row {
    margin-bottom: 15px;
    padding: 12px;
    background-color: #f5f6f0;
    border-radius: 4px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.close-btn {
    background: none;
    border: none;
    color: #ebeddf;
    font-size: 24px;
    cursor: pointer;
    padding: 5px;
}

.close-btn:hover {
    opacity: 0.8;
}



</style>
