export type PersonalInfo = {
    id: number;
    name: string;
    description: string;
    avatar: string;
};

export const personaldata: PersonalInfo[] = [
        {
        id: 1,
        name: 'John Doe',
        description: 'Software Engineer',
        avatar: 'https://randomuser.me/api/portraits/men/1.jpg',
    },
    {
        id: 2,
        name: 'Jane Smith',
        description: 'Product Manager',
        avatar: 'https://randomuser.me/api/portraits/women/1.jpg',
    },
    {
        id: 3,
        name: 'Alice Johnson',
        description: 'UX Designer',
        avatar: 'https://randomuser.me/api/portraits/women/2.jpg',
    },
    {
        id: 4,
        name: 'Bob Brown',
        description: 'Data Scientist',
        avatar: 'https://randomuser.me/api/portraits/men/2.jpg',
    }
]