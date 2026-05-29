import { FlatList , Text, ScrollView, View} from "react-native"

const data = [
    {
        "id" : 1,
        "name" : "JavaScript",
        "description" : "JavaScript is a versatile programming language commonly used for web development. It allows developers to create interactive and dynamic web pages by manipulating the Document Object Model (DOM) and handling events. JavaScript can be used on both the client-side and server-side, making it a popular choice for building web applications."
    },
    {
        "id" : 2,
        "name" : "React",
        "description" : "React is a JavaScript library for building user interfaces. It allows developers to create reusable UI components and efficiently update the DOM when data changes. React uses a virtual DOM to optimize rendering performance and provides a declarative syntax for defining UI components. It is widely used for building single-page applications and mobile applications."
    },
    {
        "id" : 3,
        "name" : "Node.js",
        "description" : "Node.js is a JavaScript runtime built on Chrome's V8 JavaScript engine. It allows developers to run JavaScript code on the server-side, enabling the development of scalable and high-performance web applications. Node.js uses an event-driven, non-blocking I/O model, making it efficient for handling concurrent requests. It has a vast ecosystem of libraries and frameworks, making it a popular choice for backend development."
    },
    {
        "id" : 4,
        "name" : "Python",
        "description" : "Python is a high-level programming language known for its simplicity and readability. It has a wide range of applications, including web development, data analysis, machine learning, and automation. Python has a large standard library and a vibrant community that contributes to its extensive ecosystem of third-party packages. It is often used for scripting, prototyping, and building complex applications."
    },
    {
        "id" : 5,
        "name" : "Django",
        "description" : "Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design. It provides a robust set of tools and features for building secure and scalable web applications. Django follows the model-view-controller (MVC) architectural pattern and includes an ORM (Object-Relational Mapping) for database management. It is widely used for developing complex web applications and APIs."
    },
    {
        "id" : 6,
        "name" : "Flutter",
        "description" : "Flutter is an open-source UI software development kit created by Google. It allows developers to build natively compiled applications for mobile, web, and desktop from a single codebase. Flutter uses the Dart programming language and provides a rich set of pre-designed widgets and tools for creating visually appealing and responsive user interfaces. It is gaining popularity for cross-platform app development."
    },
    {
        "id" : 7,
        "name" : "Swift",
        "description" : "Swift is a powerful and intuitive programming language developed by Apple for iOS, macOS, watchOS, and tvOS app development. It is designed to be fast, safe, and easy to use. Swift provides modern syntax and features that make it easier for developers to write clean and efficient code. It has gained popularity among iOS developers for building high-performance applications."
    },
    {
        "id" : 8,
        "name" : "Kotlin",
        "description" : "Kotlin is a statically typed programming language that runs on the Java Virtual Machine (JVM). It is fully interoperable with Java and is often used for Android app development. Kotlin offers modern features such as null safety, extension functions, and coroutines, which make it a popular choice for building robust and efficient applications. It has gained significant traction in the Android development community."
    },
    {
        "id" : 9,
        "name" : "Ruby on Rails",
        "description" : "Ruby on Rails, often referred to as Rails, is a web application framework written in the Ruby programming language. It follows the convention over configuration (CoC) and don't repeat yourself (DRY) principles, which promote efficient and maintainable code. Rails provides a set of tools and libraries for building web applications quickly and easily. It is known for its simplicity and developer-friendly environment."
    },
    {
        "id" : 10,
        "name" : "Go",
        "description" : "Go, also known as Golang, is a statically typed programming language developed by Google. It is designed for simplicity, efficiency, and scalability. Go has built-in support for concurrent programming and is often used for building web servers, network tools, and distributed systems. It has a growing ecosystem of libraries and frameworks, making it a popular choice for backend development."
    }
]

export default function SkillScreen() {
    return(
        <FlatList
            data={data}
            numColumns={3}
            keyExtractor={(item) => item.id.toString()}
            renderItem={({ item }) => (
                <View style={{ flex: 1, margin: 10, padding: 10, backgroundColor: '#f0f0f0', borderRadius: 8 }}>
                    <Text>{item.name}</Text>
                    <Text>{item.description}</Text>
                </View>
            )}
        />
    )
}