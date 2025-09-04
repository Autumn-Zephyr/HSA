<template>
  <!-- <div class="statistics-container">
    <div class="chart-section">
      <div class="chart-card">
        <h3>User Distribution</h3>
        <Bar :data="userChartData" :options="barOptions" />
      </div>
      <div class="chart-card">
        <h3>Request Status Distribution</h3>
        <Pie :data="requestChartData" :options="pieOptions" />
      </div>
    </div>
  </div> -->
  <div class="statistics-container">
    <div v-if="error" class="error-message">
      {{ error }}
    </div>
    <div v-else class="chart-section">
      <template v-if="isAdmin">
        <div class="chart-card">
          <h3>User Distribution</h3>
          <Bar v-if="hasData" :data="userChartData" :options="barOptions" />
          <div v-else class="loading">Loading...</div>
        </div>
        <div class="chart-card">
          <h3>Request Status Distribution</h3>
          <Pie v-if="hasData" :data="requestChartData" :options="pieOptions" />
          <div v-else class="loading">Loading...</div>
        </div>
      </template>


      <template v-else>
        <div class="chart-card">
          <h3>Your Request Status Distribution</h3>
          <Pie v-if="hasCustomerData" :data="customerRequestChartData" :options="pieOptions" />
          <div v-else class="loading">Loading...</div>
        </div>
        <div class="stats-summary">
          <div class="stat-card pending">
            <h4>Pending</h4>
            <p>{{ customerStats.pending || 0 }}</p>
          </div>
          <div class="stat-card accepted">
            <h4>Accepted</h4>
            <p>{{ customerStats.accepted || 0 }}</p>
          </div>
          <div class="stat-card completed">
            <h4>Completed</h4>
            <p>{{ customerStats.completed || 0 }}</p>
          </div>
          <div class="stat-card rejected">
            <h4>Rejected</h4>
            <p>{{ customerStats.rejected || 0 }}</p>
          </div>
        </div>
      </template>
    </div>
  </div>
</template>

<script>
import { Bar, Pie } from 'vue-chartjs';
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend, ArcElement } from 'chart.js';
import { adminService, customerService } from '@/services/api';

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend, ArcElement);

export default {
  name: 'Statistics',
  components: { Bar, Pie },
  props: {
    username: {
      type: String,
      default: null
    }
  },
  data() {
    return {
      error: null,
      customerStats: {
        pending: 0,
        accepted: 0,
        completed: 0,
        rejected: 0
      },
      userChartData: {
        labels: ['Professionals', 'Customers'],
        datasets: [{
          // label: 'User Distribution',
          data: [0, 0],
          backgroundColor: [
                            'rgba(255, 99, 132, 0.7)',
                            'rgba(255, 159, 64, 0.7)'
                        ],
                        borderColor: [
                            'rgba(255, 99, 132, 1)',
                            'rgba(255, 159, 64, 1)'
                        ],
                        borderWidth: 2,
                        hoverOffset: 8,
        }]
      },
      requestChartData: {
          labels: ['Ongoing', 'Completed', 'Pending', 'Rejected'],
          datasets: [{
              data: [0, 0, 0, 0],
              backgroundColor: [
                            'rgba(255, 205, 86, 0.7)', 
                            'rgba(220, 53, 69, 0.7)',
                            'rgba(0, 123, 255, 0.7)', 
                            'rgba(40, 167, 69, 0.7)'  
                        ],
                        borderColor: [
                            'rgba(255, 205, 86, 1)',
                            'rgba(220, 53, 69, 1)',
                            'rgba(0, 123, 255, 1)',
                            'rgba(40, 167, 69, 1)'
                        ],
                        borderWidth: 2,
                        barThickness: 40
          }]
      },
      barOptions: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: {
            position: 'top'
          },
          title: {
            display: true,
            text: 'User Distribution'
          }
        }
      },
      pieOptions: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: {
            position: 'top'
          }
        }
      }
    }
  },
  async created() {
    // try {
    //   const stats = await adminService.getStatistics();
      
    //   // Update user distribution data
    //   this.userChartData.datasets[0].data = [
    //     stats.data.professional_count,
    //     stats.data.customer_count
    //   ];

    //   // Update request status data
    //   this.requestChartData.datasets[0].data = [
    //     stats.data.ongoing_requests,
    //     stats.data.completed_requests,
    //     stats.data.pending_requests
    //   ];
    // } catch (error) {
    //   console.error('Error fetching statistics:', error);
    // }

    if (this.isAdmin) {
      await this.loadAdminStatistics();
    } else {
      await this.loadCustomerStatistics();
    }

  },
  computed: {
    isAdmin() {
      return !this.username;
    },
    hasCustomerData() {
      return Object.values(this.customerStats).some(value => value > 0);
    },
    customerRequestChartData() {
      return {
        labels: ['Pending', 'Accepted', 'Completed', 'Rejected'],
        datasets: [{
          data: [
            this.customerStats.pending,
            this.customerStats.accepted,
            this.customerStats.completed,
            this.customerStats.rejected
          ],
          backgroundColor: [
            'rgba(125, 148, 227, 0.7)',  // Light blue for Ongoing
            'rgba(31, 125, 83, 0.7)',    // Light green for Completed
            'rgba(39, 58, 142, 0.7)',    // Navy blue for Pending
            'rgba(220, 53, 69, 0.7)'     // Light red for Rejected
          ],
          borderColor: [
            'rgba(125, 148, 227, 1)',
            'rgba(31, 125, 83, 1)',
            'rgba(39, 58, 142, 1)',
            'rgba(220, 53, 69, 1)'
          ],
          borderWidth: 2
        }]
      }
    },
    hasData() {
      return this.userChartData.datasets[0].data.some(value => value > 0) ||
            this.requestChartData.datasets[0].data.some(value => value > 0);
    }
  },
  // mounted() {
  //   this.loadAdminStatistics();
  //   // this.loadCustomerStatistics();
  // },
  methods: {
    async loadAdminStatistics() {
      try {
        const stats = await adminService.getStatistics();

        // Create new dataset objects to force reactivity
        this.userChartData = {
          ...this.userChartData,
          datasets: [{
            ...this.userChartData.datasets[0],
            data: [
              stats.data.professional_count,
              stats.data.customer_count
            ]
          }]
        };

        this.requestChartData = {
          ...this.requestChartData,
          datasets: [{
            ...this.requestChartData.datasets[0],
            data: [
              stats.data.ongoing_requests,
              stats.data.completed_requests,
              stats.data.pending_requests,
              stats.data.rejected_requests
            ]
          }]
        };
        console.log('Blah'); // Debug log
      } catch (error) {
        console.error('Error fetching statistics:', error);
      }
    },
    async loadCustomerStatistics() {
      try {
        const response = await customerService.getMyRequests(this.username);
        const requests = response.data;

        this.customerStats = {
          pending: requests.filter(req => req.acceptance === 'Pending').length,
          accepted: requests.filter(req => req.acceptance === 'Accepted' && !req.work_status).length,
          completed: requests.filter(req => req.work_status).length,
          rejected: requests.filter(req => req.acceptance === 'Rejected').length
        };
        console.log('Blah');
      } catch (error) {
        console.error('Error loading customer statistics:', error);
        this.error = 'Failed to load your statistics';
      }
    }
  }
}





</script>

<style scoped>
.statistics-container {
  min-height: 100vh;
  padding: 20px;
  background-color: #d4dcf5;
}

.chart-section {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 20px;
  margin-top: 20px;
}

.chart-card {
  background-color: #ffffff;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 10px rgb(97, 130, 205);
  height: 600px;
  display: flex;
  flex-direction: column;
}

.chart-card h3 {
  color: #273a8e;
  margin-bottom: 20px;
  text-align: center;
  flex-shrink: 0; 
}

.chart-card > canvas {
  flex: 1;
  max-height: calc(100% - 60px); 
}

@media (max-width: 768px) {
  .chart-section {
    grid-template-columns: 1fr;
  }
}

.stats-summary {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-top: 20px;
}

.stat-card {
  padding: 20px;
  border-radius: 8px;
  text-align: center;
  color: #f1f5e6;
}

.stat-card h4 {
  margin: 0;
  font-size: 1.2em;
}

.stat-card p {
  margin: 10px 0 0;
  font-size: 2em;
  font-weight: bold;
}

.pending {
  background-color: #7d94e3;
}

.accepted {
  background-color: #1F7D53;
}

.completed {
  background-color: #273a8e;
}

.rejected {
  background-color: #dc3545;
}



</style>