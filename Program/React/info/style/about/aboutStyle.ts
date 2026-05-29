import { StyleSheet } from "react-native";
export const styles = StyleSheet.create({
    screen: {
        flex: 1,
        backgroundColor: '#f0f0f0',
        padding: 16,
    },
    outerCard: {
        backgroundColor: 'red',
        borderRadius: 12,
        padding: 16,
        elevation: 6,
        gap: 12,
    },
    title: {
        color: 'white',
        fontSize: 16,
        fontWeight: 'bold',
    },
    innerCard: {
        backgroundColor: 'white',
        borderRadius: 8,
        padding: 16,
        elevation: 3,
        alignItems: 'center',
    },
    innerText: {
        color: 'red',
        fontWeight: 'bold',
    },
    square: {
        backgroundColor: 'lightgray',
        borderRadius: 8,
        padding: 16,
        elevation: 3,
        marginTop: 32,
        height: 200,
        width: 200,
        alignItems: 'center',
        justifyContent: 'center',
    }
});