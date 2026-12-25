---
title: Độ trải không co lại
source: content/F4-experiments-and-statistics/07-variation-is-the-news/04-spread-does-not-shrink.md
source_hash: 1bf39ef4
translator: agent:f4-ch07
reviewed_by: ""
---

Đây là ý mà người mới thường hiểu sai nhất. Đo mười con chim sẻ và tính độ lệch chuẩn của chiều dài cánh chúng. Giờ đo một nghìn con chim sẻ cùng loại trong cùng khu rừng. Điều gì xảy ra với độ lệch chuẩn? Nó không nhỏ đi. Nó lắng xuống một giá trị ổn định, độ trải thật của chiều dài cánh trong quần thể chim sẻ ấy, và giá trị đó là gì thì là nấy. Một nghìn con chim sẻ ghim nó chặt hơn mười con, nhưng chúng không làm các con chim giống nhau hơn. Độ trải thuộc về các con chim, không thuộc về cỡ mẫu của bạn.

Điều này đáng dừng lại, vì một con số khác thì co lại theo mẫu, và hai thứ dễ lẫn. Độ lệch chuẩn của các cá thể giữ vững. Thứ co lại là sự bất định của trung bình. Khi bạn lấy trung bình mười con chim sẻ, trung bình bạn được có thể rơi cách xa chiều dài cánh trung bình thật, vì mười con chim là một mẫu nhỏ và may rủi. Khi bạn lấy trung bình một nghìn con, trung bình rơi gần sự thật, vì một mẫu lớn không thể lệch xa lâu. Vậy thu thập thêm dữ liệu làm trung bình chắc hơn trong khi để yên độ trải của các cá thể. @fig:f4-07-spread-stays cho thấy cả hai sự thật trong một bức tranh: ba mẫu, mười, một trăm và một nghìn con chim, giữ gần cùng bề rộng, trong khi dấu cho trung bình vững lại trên giá trị thật.

::: figure fig:f4-07-spread-stays {fig=f4-07-spread-stays width=0.85 alt="Ba biểu đồ tần suất xếp chồng, cho các mẫu mười, một trăm và một nghìn con chim. Cả ba có gần cùng bề rộng từ trái sang phải, cho thấy cùng độ trải của chiều dài cánh, và điều này được ghi nhãn độ trải giữ nguyên. Các cột trở nên mượt và đều hơn từ biểu đồ trên xuống biểu đồ dưới khi mẫu lớn lên. Một đường thẳng đứng duy nhất của trung bình thật chạy xuống qua cả ba, và một dấu nhỏ cho mỗi trung bình mẫu nằm gần đường ấy hơn khi mẫu lớn lên, ghi nhãn trung bình lắng về sự thật."}
Ba mẫu của cùng các con chim, lớn từ mười đến một nghìn. Bề rộng của mỗi biểu đồ tần suất giữ gần như cũ, vì độ trải của các cá thể thuộc về quần thể. Dấu cho trung bình, ngược lại, lắng về giá trị thật khi mẫu lớn lên. Thêm dữ liệu làm vững trung bình, không làm vững độ trải.
:::

Bạn có thể thấy vì sao từ hai việc một mẫu làm. Một mẫu là một cửa sổ nhìn vào một quần thể, và một cửa sổ lớn hơn cho một cái nhìn sắc hơn về hai thứ riêng. Nó cho một cái nhìn sắc hơn về độ trải: với mười con chim độ lệch chuẩn của bạn có thể ra \qty{2.6}{mm} hay \qty{3.4}{mm} theo may rủi của mẫu, trong khi với một nghìn con nó sẽ nằm gần giá trị thật \qty{3}{mm} mỗi lần. Ước lượng độ trải vững lại, nhưng độ trải nó đang ước lượng không đổi. Và nó cho một cái nhìn sắc hơn về trung bình, theo một nghĩa mạnh hơn: không chỉ ước lượng trung bình vững lại, mà bản thân trung bình có thể được ghim chặt tùy ý bằng cách đo thêm, vì sai số trong một trung bình lớn triệt tiêu. Sự thật thứ hai ấy là sai số chuẩn, và nó là trọn vẹn chương sau [[standard-error>]].

::: check chk:f4-07-which-shrinks
Bạn đo chiều dài đuôi của hai mươi con thằn lằn rồi của hai nghìn con thằn lằn cùng loại. Với mỗi trong hai con số dưới đây, nói nó nhỏ đi nhiều, giữ gần như cũ, hay không thể biết nếu không có dữ liệu: độ lệch chuẩn của các chiều dài đuôi, và trung bình mẫu của bạn có khả năng nằm cách trung bình đuôi thật bao xa.
:::

Hệ quả thực dụng là một quy tắc để đọc và viết báo cáo. Khi một bài báo nói trung bình là chừng này, cộng trừ chừng kia, bạn phải biết cộng trừ đó là độ trải nào. Nếu nó là độ lệch chuẩn, nó cho biết các cá thể tán xạ thế nào, và một nghiên cứu lớn hơn sẽ báo cáo cộng trừ gần như cũ. Nếu nó là sai số chuẩn, nó cho biết trung bình được ghim chặt đến đâu, và một nghiên cứu lớn hơn sẽ báo cáo một cộng trừ nhỏ hơn. Hai thứ mang thông điệp trái ngược về điều thêm dữ liệu sẽ làm, nên một hình hay một bảng không nói nó cho thấy thứ nào thì không đọc được chút nào. Đây là vì sao chương sau kết thúc bằng một quy tắc rõ ràng: mọi thanh sai số phải nói nó là gì.

::: check chk:f4-07-report-reads
Một báo cáo cho chiều dài lá trung bình \qty{10}{cm} và một cộng trừ \qty{1.6}{cm}, nhưng không nói \qty{1.6}{cm} là một độ lệch chuẩn hay một sai số chuẩn. Vì sao việc nó là thứ nào lại quan trọng, và một nghiên cứu lớn hơn nhiều sẽ làm gì với mỗi trong hai?
:::
