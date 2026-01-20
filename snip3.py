import os 

template = """
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <title>{{ club_name }}</title>
</head>

<body style="margin:0; padding:0; background:#ffffff; font-family: Arial, Helvetica, sans-serif;">

<table width="100%" cellpadding="0" cellspacing="0">
    <tr>
    <td align="center">

        <!-- TIÊU ĐỀ CLB -->
        <h2 style="margin:20px 0 10px; font-size:28px; font-weight:bold;">
        {{ club_name }}
        </h2>

        <!-- KHUNG CHÍNH -->
        <table width="700" cellpadding="0" cellspacing="0" style="border-radius:8px; overflow:hidden;">

        <!-- THANH TRÊN -->
        <tr>
            <td style="background:#0D47A1; height:50px; padding-left:16px;">
            <span style="display:inline-block; width:14px; height:14px; background:#fff; border-radius:50%; margin-right:8px;"></span>
            <span style="display:inline-block; width:14px; height:14px; background:#fff; border-radius:50%; margin-right:8px;"></span>
            <span style="display:inline-block; width:14px; height:14px; background:#fff;"></span>
            </td>
        </tr>

        <!-- NỘI DUNG -->
        <tr>
            <td style="background:#AED6FF; padding:40px; color:#1A237E;">

            <h1 style="margin:0 0 20px; font-size:42px;">
                {{ workshop_title }}
            </h1>

            <!-- CHẤM TRÒN -->
            <div style="margin-bottom:20px;">
                <span style="display:inline-block; width:16px; height:16px; border:2px solid #fff; border-radius:50%; margin-right:8px;"></span>
                <span style="display:inline-block; width:16px; height:16px; border:2px solid #fff; border-radius:50%; margin-right:8px;"></span>
                <span style="display:inline-block; width:16px; height:16px; border:2px solid #fff; border-radius:50%; margin-right:8px;"></span>
                <span style="display:inline-block; width:16px; height:16px; border:2px solid #fff; border-radius:50%; margin-right:8px;"></span>
                <span style="display:inline-block; width:16px; height:16px; border:2px solid #fff; border-radius:50%;"></span>
            </div>

            <!-- DANH SÁCH -->
            <ul style="font-size:20px; line-height:1.6; padding-left:20px;">
                <li>{{ line_1 }}</li>
                <li>{{ line_2 }}</li>
                <li>{{ line_3 }}</li>
                <li>{{ line_4 }}</li>
            </ul>

            </td>
        </tr>
        </table>

        <!-- THÔNG TIN DƯỚI -->
        <div style="margin:24px 0; font-size:18px; text-align:left; width:700px;">
        <strong>Thời gian:</strong> {{ event_date }}<br>
        <strong>Địa điểm:</strong> {{ location }}<br>
        <strong>Website:</strong> {{ website }}
        </div>

    </td>
    </tr>
</table>

</body>
</html>

"""

os.makedirs("Final_project/poster_templates/html_templates")
with open("Final_project/poster_templates/html_templates/poster.html", "w", encoding="utf-8") as f:
    f.write(template)
    print("Save as html file done!")

os.makedirs("Final_project/poster_templates/plain_text")
with open("Final_project/poster_templates/plain_text/poster.txt", "w", encoding="utf-8") as f:
    f.write(template)
    print("Save as text file done!")