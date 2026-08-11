<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Instagram Home</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background-color: #fafafa;
            color: #222;
        }

        /* Navbar */
        .navbar {
            height: 60px;
            background-color: white;
            border-bottom: 1px solid #ddd;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 30px;
            position: sticky;
            top: 0;
        }

        .logo {
            font-size: 24px;
            font-weight: bold;
        }

        .search {
            width: 250px;
            padding: 9px 15px;
            border: 1px solid #ddd;
            border-radius: 8px;
            background-color: #f5f5f5;
            outline: none;
        }

        .nav-icons {
            display: flex;
            gap: 20px;
            font-size: 22px;
        }

        /* Main */
        .container {
            width: 900px;
            max-width: 95%;
            margin: 30px auto;
            display: grid;
            grid-template-columns: 600px 250px;
            gap: 30px;
        }

        /* Stories */
        .stories {
            background-color: white;
            border: 1px solid #ddd;
            border-radius: 8px;
            padding: 15px;
            display: flex;
            gap: 18px;
            overflow-x: auto;
        }

        .story {
            text-align: center;
            min-width: 65px;
        }

        .story-image {
            width: 60px;
            height: 60px;
            border-radius: 50%;
            background: linear-gradient(45deg, #feda75, #d62976, #4f5bd5);
            padding: 3px;
            margin-bottom: 5px;
        }

        .story-image img {
            width: 100%;
            height: 100%;
            border-radius: 50%;
            border: 3px solid white;
            object-fit: cover;
        }

        .story p {
            font-size: 12px;
        }

        /* Post */
        .post {
            background-color: white;
            border: 1px solid #ddd;
            border-radius: 8px;
            margin-top: 20px;
            overflow: hidden;
        }

        .post-header {
            display: flex;
            align-items: center;
            padding: 12px;
        }

        .profile {
            width: 40px;
            height: 40px;
            border-radius: 50%;
            background-color: #ddd;
            margin-right: 10px;
        }

        .username {
            font-weight: bold;
        }

        .post-image {
            width: 100%;
            height: 450px;
            object-fit: cover;
            background-color: #ddd;
        }

        .post-actions {
            padding: 12px;
            font-size: 25px;
            display: flex;
            gap: 18px;
        }

        .post-content {
            padding: 0 12px 15px;
        }

        .likes {
            font-weight: bold;
            margin-bottom: 8px;
        }

        .caption {
            margin-bottom: 8px;
        }

        .comments {
            color: #777;
        }

        /* Sidebar */
        .sidebar {
            background-color: white;
            padding: 20px;
            border: 1px solid #ddd;
            border-radius: 8px;
            height: fit-content;
        }

        .user-profile {
            display: flex;
            align-items: center;
            margin-bottom: 25px;
        }

        .user-profile img {
            width: 50px;
            height: 50px;
            border-radius: 50%;
            margin-right: 12px;
        }

        .suggestions-title {
            font-weight: bold;
            margin-bottom: 15px;
        }

        .suggestion {
            display: flex;
            align-items: center;
            margin-bottom: 15px;
        }

        .suggestion img {
            width: 40px;
            height: 40px;
            border-radius: 50%;
            margin-right: 10px;
        }

        .follow {
            margin-left: auto;
            color: #0095f6;
            font-weight: bold;
            font-size: 13px;
        }

        /* Responsive */
        @media (max-width: 750px) {
            .container {
                display: block;
                width: 600px;
            }

            .sidebar {
    <nav class="navbar">

            class="search" 
            placeholder="Search"
        >

        <div class="nav-icons">
            <span>⌂</span>


    <!-- Main Container -->
    <div class="container">

        <main>

            <!-- Stories -->
            <div class="stories">

                <div class="story">
                    <div class="story-image">
                        <img src="https://i.pravatar.cc/100?img=1">
                    </div>
                    <p>john</p>
                </div>

                <div class="story">
                    <div class="story-image">
                        <img src="https://i.pravatar.cc/100?img=2">
                    </div>
                    <p>alex</p>
                </div>

                <div class="story">
                    <div class="story-image">
                        <img src="https://i.pravatar.cc/100?img=3">
                    </div>
                    <p>robert</p>
                </div>

                <div class="story">
                    <div class="story-image">
                        <img src="https://i.pravatar.cc/100?img=4">


            <!-- Post -->
                        src="https://i.pravatar.cc/100?img=12"
                    >

                <img 
                    class="post-image"
                    src="https://picsum.photos/600/450"
                    alt="Post"
                >

                <div class="post-actions">
                    <span>♡</span>
                    <span>💬</span>
                    <span>➤</span>
                    <span style="margin-left:auto;">🔖</span>
                </div>

                <div class="post-content">

                    <div class="likes">
            <div class="suggestions-title">
                Suggested for you
            </div>


            <div class="suggestion">

                <img src="https://i.pravatar.cc/100?img=6">

                <strong>rahul_dev</strong>

                <span class="follow">
                    Follow
                </span>

            </div>


            <div class="suggestion">

                <img src="https://i.pravatar.cc/100?img=7">

                <strong>john_code</strong>

                <span class="follow">
                    Follow
                </span>

            </div>


            <div class="suggestion">

                <img src="https://i.pravatar.cc/100?img=8">

                <strong>sarah_dev</strong>

                <span class="follow">
                    Follow
                </span>

            </div>

        </aside>

    </div>

</body>
</html>                        1,245 likes
                </div>

            </div>


                    </div>


                <div>
                    <strong>akash_dev</strong>
                    <p>Akash</p>
                    <div class="caption">
                        <strong>akash_dev</strong>
                        Working on my new project 🚀
                <img 
                    src="https://i.pravatar.cc/100?img=12"
                >
                    </div>

        <aside class="sidebar">

            <div class="user-profile">

                    <div class="comments">
                        View all 35 comments
                    </div>


        <!-- Sidebar -->
                </div>

            </div>

        </main>


                    <span class="username">
                        akash_dev
                    </span>

                </div>
            <div class="post">

                <div class="post-header">

                    <img 
                        class="profile"
                    </div>
                    <p>sarah</p>
                </div>


            </div>
                <div class="story">
                    <div class="story-image">
                        <img src="https://i.pravatar.cc/100?img=5">
                    </div>
                    <p>mike</p>
                </div>
            <span>♡</span>
            <span>✉</span>
            <span>👤</span>
        </div>

    </nav>
        <div class="logo">
            Instagram
        </div>

        <input 
            type="text" 
                display: none;
            }

<body>

    <!-- Navbar -->

            .search {
                display: none;
        }
    </style>
</head>

