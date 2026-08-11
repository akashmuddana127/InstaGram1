```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Messages</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: #fafafa;
            color: #222;
        }

        /* Navbar */
        .navbar {
            height: 60px;
            background: white;
            border-bottom: 1px solid #ddd;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 30px;
        }

        .logo {
            font-size: 24px;
            font-weight: bold;
        }

        .nav-icons {
            display: flex;
            gap: 20px;
            font-size: 22px;
        }

        /* Main Messages Container */
        .messages-container {
            width: 1000px;
            max-width: 95%;
            height: 650px;
            margin: 30px auto;
            background: white;
            border: 1px solid #ddd;
            border-radius: 10px;
            display: flex;
            overflow: hidden;
        }

        /* Left Side */
        .chat-list {
            width: 350px;
            border-right: 1px solid #ddd;
        }

        .chat-header {
            height: 70px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 20px;
            border-bottom: 1px solid #eee;
        }

        .chat-header h2 {
            font-size: 20px;
        }

        .new-message {
            font-size: 24px;
            cursor: pointer;
        }

        .search-box {
            padding: 15px;
        }

        .search-box input {
            width: 100%;
            padding: 10px 15px;
            border: none;
            background: #f2f2f2;
            border-radius: 8px;
            outline: none;
        }

        /* Users */
        .user {
            display: flex;
            align-items: center;
            padding: 13px 18px;
            cursor: pointer;
        }

        .user:hover {
            background: #f5f5f5;
        }

        .user.active {
            background: #efefef;
        }

        .user img {
            width: 52px;
            height: 52px;
            border-radius: 50%;
            margin-right: 12px;
        }

        .user-info {
            flex: 1;
        }

        .user-name {
            font-weight: bold;
            margin-bottom: 5px;
        }

        .last-message {
            color: #777;
            font-size: 13px;
        }

        .time {
            color: #999;
            font-size: 11px;
        }

        /* Right Chat */
        .chat-window {
            flex: 1;
            display: flex;
            flex-direction: column;
        }

        .chat-user {
            height: 70px;
            border-bottom: 1px solid #ddd;
            display: flex;
            align-items: center;
            padding: 0 20px;
        }

        .chat-user img {
            width: 45px;
            height: 45px;
            border-radius: 50%;
            margin-right: 12px;
        }

        .chat-user-info strong {
            display: block;
            margin-bottom: 4px;
        }

        .chat-user-info span {
            color: #777;
            font-size: 13px;
        }

        /* Messages */
        .chat-messages {
            flex: 1;
            padding: 25px;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        .message {
            max-width: 65%;
            padding: 10px 15px;
            border-radius: 20px;
            font-size: 14px;
        }

        .received {
            background: #efefef;
            align-self: flex-start;
        }

        .sent {
            background: #3797f0;
            color: white;
            align-self: flex-end;
        }

        /* Message Input */
        .message-input {
            padding: 15px;
            border-top: 1px solid #ddd;
            display: flex;
            gap: 10px;
        }

        .message-input input {
            flex: 1;
            padding: 12px 15px;
            border: 1px solid #ddd;
            border-radius: 25px;
            outline: none;
        }

        .send-btn {
            border: none;
            background: #3797f0;
            color: white;
            padding: 0 20px;
            border-radius: 25px;
            cursor: pointer;
        }

        .send-btn:hover {
            background: #1877d2;
        }

        /* Responsive */
        @media (max-width: 700px) {

            .messages-container {
                width: 100%;
                height: calc(100vh - 60px);
                margin: 0;
                border: none;
                border-radius: 0;
            }

            .chat-list {
                width: 100%;
            }

            .chat-window {
                display: none;
            }

            .navbar {
                padding: 0 15px;
            }
        }
    </style>
</head>

<body>

    <!-- Navbar -->
    <nav class="navbar">

        <div class="logo">
            Instagram
        </div>

        <div class="nav-icons">
            <span>⌂</span>
            <span>♡</span>
            <span>✉</span>
    <div class="messages-container">

            </div>

            <div class="search-box">
                <input 
            <!-- User 1 -->
            <div class="user active">

                <img src="https://i.pravatar.cc/100?img=1">

                <div class="user-info">
                    <div class="user-name">
                        Rahul
                    </div>

                    <div class="last-message">
                        Hey! How are you?
                    </div>
                </div>

                <div class="time">
                    2m
                </div>

            </div>


            <!-- User 2 -->
            <div class="user">

                <img src="https://i.pravatar.cc/100?img=2">

                <div class="user-info">
                    <div class="user-name">
                        Sarah
                    </div>

                    <div class="last-message">
                        See you tomorrow!
                    </div>
                </div>

                <div class="time">
                    10m
                </div>

            </div>


            <!-- User 3 -->
            <div class="user">

                <img src="https://i.pravatar.cc/100?img=3">

                <div class="user-info">
                    <div class="user-name">
                        John
                    </div>

                    <div class="last-message">
                        Nice project 👍
                    </div>
                </div>

                <div class="time">
                    1h
                </div>

            </div>


            <!-- User 4 -->
            <div class="user">

                <img src="https://i.pravatar.cc/100?img=4">

                <div class="user-info">
                    <div class="user-name">
                        Mike
                    </div>

                    <div class="last-message">
                        Thank you!
                    </div>
                </div>

                <div class="time">
                    3h
                </div>

            </div>


            <!-- User 5 -->
            <div class="user">

                <img src="https://i.pravatar.cc/100?img=5">

                <div class="user-info">
                    <div class="user-name">
                        Alex
                    </div>

                    <div class="last-message">
                        Let's start the project.
                    </div>
                </div>

                <div class="time">
                    1d
                </div>

            </div>

        </div>


        <!-- Chat Window -->
        <div class="chat-window">

            <!-- Chat Header -->
            <div class="chat-user">

                <img src="https://i.pravatar.cc/100?img=1">

                <div class="chat-user-info">

                    <strong>Rahul</strong>

                    <span>
                        Active now
                    </span>

                </div>

            </div>


            <!-- Messages -->
            <div class="chat-messages">

                <div class="message received">
                    Hey! How are you?
                </div>

                <div class="message sent">
                    I'm good! How are you?
                </div>

                <div class="message received">
                    I'm doing great.
                </div>

                <div class="message received">
                    Did you finish your project?
                </div>

                <div class="message sent">
                    Yes! I finished the first version.
                </div>

                <div class="message received">
                    That's awesome! 🚀
                </div>

            </div>


            <!-- Message Input -->
            <div class="message-input">

                <input 
                    type="text" 
                    placeholder="Message..."
                >

                <button class="send-btn">
                    Send
                </button>

            </div>

        </div>

    </div>

</body>
</html>
```
                    type="text" 
                    placeholder="Search messages"
                >
            </div>


        <!-- Chat List -->
        <div class="chat-list">

            <div class="chat-header">
                <h2>Messages</h2>
                <span class="new-message">✎</span>
            <span>👤</span>
        </div>

    </nav>


