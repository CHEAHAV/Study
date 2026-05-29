// app/composables/useBookData.js
export const useBookData = () => {
    const items = [
        { title: "ធ្វើតាមបេះដូង (Follow Your Heart)", author: "Andrew Matthews", status: "កំពុងអាន", statusType: "reading" },
        { title: "គំនិតផ្លាស់ប្តូរជីវិត", author: "អនាមិក", status: "អានចប់ហើយ", statusType: "completed" },
        { title: "ទម្លាប់បុគ្គលឆ្នើម", author: "Stephen Covey", status: "មិនទាន់អាន", statusType: "pending" }
    ]

    return {
        items
    }
}