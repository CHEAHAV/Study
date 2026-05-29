import {Text, View , FlatList, Image, TouchableOpacity} from 'react-native';
import { styles } from '@/style/contact/contactStyle';
import { Ionicons } from '@expo/vector-icons';
import { personaldata } from '@/constants/personalInfo';

export default function ContactScreen() {
    return (
        <FlatList
            data = {personaldata}
            contentContainerStyle={{ paddingVertical: 16, gap: 8 }}
            keyExtractor={(item)=> item.id.toString()}
            renderItem={({item})=> (
                <View style={styles.card}>
                    <Image source={{ uri: item.avatar }} style={styles.avatar} />
                    <View style={{ flex: 1 }}>
                        <Text style={styles.title}>{item.name}</Text>
                        <Text style={styles.description}>{item.description}</Text>
                    </View>
                    <TouchableOpacity style={styles.button} onPress={() => alert(`Contacting ${item.name}`)}>
                        {/* <Text style={styles.buttonText}>Contact</Text> */}
                        <Ionicons name="chatbubble" size={24} color="white" />
                    </TouchableOpacity>
                </View>
            )}
        />
    );
}