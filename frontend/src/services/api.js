import axios from 'axios';

const API_URL = 'http://localhost:5000';

export const authService = {
    login(username, password) {
        return axios.post(`${API_URL}/`, {
            username,
            password
        });
    },
    register(formData) {
        console.log(formData);
        return axios.post(`${API_URL}/register/`, formData, {
            headers: {
                'Content-Type': 'multipart/form-data'
            }
        });
    },
    getServices() {
        return axios.get(`${API_URL}/admin/services`);
    }
};

export const adminService = {
    getProfessionalRequests() {
        return axios.get(`${API_URL}/admin/professional_requests/`);
    },
    getProfessionals() {
        return axios.get(`${API_URL}/admin/professionals/`);
    },
    getCustomers() {
        return axios.get(`${API_URL}/admin/customers/`);
    },
    verifyProfessional(username) {
        return axios.get(`${API_URL}/verify_professional/${username}/`);
    },
    getProfessionalDetails(username) {
        return axios.get(`${API_URL}/admin/professional-details/${username}/`);
    },
    flagUser(username) {
        return axios.get(`${API_URL}/flagging/${username}/`);
    },
    getAllServices() {
        return axios.get(`${API_URL}/admin/services/`);
    },
    addService(serviceData) {
        return axios.post(`${API_URL}/admin/add_service/`, serviceData);
    },
    deleteService(serviceName) {
        return axios.get(`${API_URL}/delete_service/${serviceName}/`);
    },
    updateService(serviceName, serviceData) {
        return axios.post(`${API_URL}/update_service/${serviceName}/`, serviceData);
    },
    getStatistics() {
        return axios.get(`${API_URL}/admin/statistics/`, {
            headers: {
                'Content-Type': 'application/json',
                'Cache-Control': 'no-cache'
            }
        });
    },

    // async getCsv() {
    //     const res = await fetch(API_URL + "/serviceCsv", {
    //         headers: {
    //             "Authentication-Token": this.$store.state.auth_token,
    //         },
    //     });
    //     const task_id = (await res.json()).task_id;
    //     console.log(task_id);
    //     const interval = setInterval(async () => {
    //         const csv = await fetch(`${API_URL} / getCsv / ${ task_id }`, {
    //             headers: {
    //                 "Authentication-Token": this.$store.state.auth_token,
    //             },
    //         });
    //         if (csv.ok) {
    //             console.log("CSV downloaded successfully.");
    //             // window.open(${location.origin}/getCsv/${task_id});
    //             const blob = await csv.blob(); // Create a blob URL for the downloaded file
    //             const url = URL.createObjectURL(blob); // create a temporary link URL

    //             const a = document.createElement("a"); // Create a link element to trigger the download
    //             a.href = url; // Set the link URL to the blob URL
    //             a.download = `User_Requests_${ task_id }.csv`; // Set the file name
    //             document.body.appendChild(a);
    //             a.click(); // Trigger download
    //             document.body.removeChild(a);
    //             clearInterval(interval);
    //         }
    //     }, 10000);
    // },

    async downloadCSV() {
        await axios
            .get(`${ API_URL }/get-csv/requests`)
            .then((result) => {
                console.log(result.data)
                axios
                    .get(`${ API_URL }/task-result/${ result.data.result_id }`)
                    .then((responserr) => {
                        console.log("responserr", responserr.data);
                        axios
                            .get(`${ API_URL }/download/${ responserr.data.value }`, {
                                responseType: "blob",
                            })
                            .then((response) => {
                                const url = window.URL.createObjectURL(
                                    new Blob([response.data])
                                );
                                const link = document.createElement("a");
                                link.href = url;
                                link.setAttribute("download", "User_Requests.csv");
                                document.body.appendChild(link);
                                link.click();
                                document.body.removeChild(link);
                            })
                            .catch((error) => {
                                console.error("Error downloading file:", error);
                            });
                    });
            })
            .catch((error) => {
                console.error("Error downloading file:", error);
            });
    },


    // downloadCSV() {
    //     return axios.get(`${API_URL}/admin/download_report/`, {
    //         responseType: 'blob'  
    //     });
    // }
};

export const professionalService = {
    getProfile(username) {
        return axios.get(`${API_URL}/professional/${username}/profile`);
    },
    updateProfile(username, profileData) {
        return axios.post(`${API_URL}/professional/edit_profile/${username}/`, profileData);
    },
    getRequests(username) {
        return axios.get(`${API_URL}/professional/requests/${username}/`);
    },
    handleRequest(requestId, action) {
        return axios.put(`${API_URL}/professional/request_acceptance/${requestId}/${action}/`);
    },
    markRequestComplete(requestId) {
        return axios.put(`${API_URL}/professional/work_status/${requestId}/`);
    },
    getRatingsAndFeedback(username) {
        return axios.get(`${API_URL}/professional/${username}/ratings/`);
    }
};

export const customerService = {
    getAvailableServices() {
        return axios.get(`${API_URL}/customer/services/`);
    },
    editProfile(username, profileData) {
        return axios.post(`${API_URL}/customer/edit_profile/${username}/`, profileData, {
            headers: {
                'Content-Type': 'application/json'
            }
        });
    },
    // getRequest(requestID) {
    //     return axios.get(`${API_URL}/customer/get_request/${requestID}/`, {
    //         headers: {
    //             'Content-Type': 'application/json'
    //         }
    //     });
    // },
    editRequest(requestId, requestData) {
        console.log("Check");
        return axios.post(`${API_URL}/customer/edit_request/${requestId}/`, requestData, {
            headers: {
                'Content-Type': 'application/json'
            }
        });
    },
    getMyRequests(username) {
        return axios.get(`${API_URL}/customer/requests/${username}`);
    },
    requestService(requestData) {
        console.log(requestData);
        return axios.post(`${API_URL}/customer/request_service/${requestData.service_id}/`, requestData);
    },
    updateRequest(requestId, requestData) {
        console.log("Check");
        return axios.put(`${API_URL}/customer/edit_request/${requestId}/`, requestData);
    },
    deleteRequest(requestId) {
        return axios.delete(`${API_URL}/customer/delete_request/${requestId}/`);
    },
    markPayment(requestId, feedback) {
        return axios.put(`${API_URL}/customer/payment_status/${requestId}/`, feedback);
    },
    getProfile(username) {
        return axios.get(`${API_URL}/customer/${username}/profile/`);
    },
    updateProfile(username, profileData) {
        return axios.post(`${API_URL}/customer/edit_profile/${username}/`, profileData);
    },
    submitServiceRequest(requestData) {
        console.log(requestData);
        return axios.post(`${API_URL}/customer/submit_request/`, {
            service_id: requestData.service_id,
            professional_username: requestData.professional_username,
            request_date: requestData.request_date,
            customer_username: requestData.customer_username,
            service_name: requestData.service_name
        }, {
            headers: {
                'Content-Type': 'application/json'
            }
        });
    },
    getProfessionals(serviceName) {
        return axios.get(`${API_URL}/customer/professionals/${serviceName}/`);
    },
    searchServices({ query, filters }) {
        return axios.get(`${API_URL}/customer/search/`, {
            params: {
                query,
                service_name: filters.serviceName,
                location: filters.location,
                professional: filters.professional
            }
        });
    },

    getStatistics(username) {
        return axios.get(`${API_URL}/customer/statistics/${username}/`, {
            headers: {
                'Content-Type': 'application/json',
                'Cache-Control': 'no-cache'
            }
        });
    }

};
