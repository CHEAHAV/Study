import { styles } from '@/style/about/aboutStyle';
import { Text, View } from 'react-native';

export default function AboutScreen() {
    return (
        <View style={styles.screen}>

            {/* Outer card */}
            <View style={styles.outerCard}>
                <Text style={styles.title}>Outer Card</Text>

                {/* Inner card */}
                <View style={styles.innerCard}>
                    <Text style={styles.innerText}>Inner Card</Text>
                </View>

            </View>

            <View style={styles.square}>

            </View>

        </View>
    );
}
