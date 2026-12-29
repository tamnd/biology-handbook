---
title: Thỏ và linh miêu có nghe theo không?
source: content/F5-mathematical-models-in-biology/09-two-species/05-do-hares-and-lynx-obey.md
source_hash: "5c4e5a63"
translator: agent:f5-ch09
reviewed_by: ""
---

Một tấm da linh miêu nằm trên quầy của một trạm buôn. Người thư kí gạch một nét vào sổ. Đằng sau nét gạch ấy là một con linh miêu, một người đặt bẫy, một cái bẫy trong tuyết và một giá tiền. Hãy giữ cả bốn trong đầu khi bạn nhìn đồ thị nổi tiếng.

Đồ thị ở đầu chương trải từ 1845 đến 1935. Các con số của nó là nghìn tấm da, đọc từ một đường cong in trên giấy và ghép từ nhiều hơn một bộ sổ sách [@maclulich1937]. Chúng nói có bao nhiêu con vật bị bắt và bán đi. Nếu người đặt bẫy đi nhiều hơn khi thỏ nhiều, hoặc khi da linh miêu được giá, thì sổ sách cũng cho thấy điều đó.

Dù vậy, vài điều vẫn nổi lên. Trong 80 năm, từ đỉnh năm 1853 đến đỉnh năm 1933, thỏ đi tám vòng, tức mỗi vòng mười năm. Một bộ số liệu dài hơn về linh miêu, từ 1821 đến 1910, cho 9,6 năm [@elton1942].

::: lab lab:f5-09-hare-and-lynx (Thỏ và linh miêu trước mô hình đơn giản nhất) {kind=data data=hare-lynx-furs minutes=75}
*Câu hỏi.* Số liệu da thú ủng hộ những phần nào của mô hình Lotka và Volterra, và bác bỏ những phần nào?

*Dự đoán của bạn.* Trước khi vẽ, hãy viết ra mô hình nói gì về bốn điều. Vòng quay theo chiều nào? Loài nào đạt đỉnh trước? Mỗi đỉnh có cao bằng đỉnh trước không? Mỗi vòng có dài bằng nhau không? Một lượt chạy của mô hình tự lặp lại.

*Bạn cần.* Giấy kẻ ô vuông, một cây bút chì và một máy tính bỏ túi. Bảng có hai vòng của số liệu, tính bằng nghìn tấm da. Toàn bộ số liệu nằm trong thư mục dữ liệu của sách.

| Năm | Thỏ | Linh miêu | Năm | Thỏ | Linh miêu |
| --- | --- | --- | --- | --- | --- |
| 1918 | 4,5 | 6,8 | 1881 | 7,7 | 12,6 |
| 1919 | 11,2 | 3,2 | 1882 | 9,7 | 18,3 |
| 1920 | 56,6 | 3,5 | 1883 | 43,1 | 35,1 |
| 1921 | 69,6 | 9,9 | 1884 | 52,2 | 43,8 |
| 1922 | 77,7 | 20,3 | 1885 | 134,9 | 65,7 |
| 1923 | 80,5 | 32,0 | 1886 | 134,9 | 79,3 |
| 1924 | 73,4 | 42,4 | 1887 | 103,8 | 51,6 |
| 1925 | 36,9 | 49,1 | 1888 | 46,1 | 32,6 |
| 1926 | 4,6 | 54,0 | 1889 | 15,0 | 22,4 |
| 1927 | 2,5 | 52,2 | | | |
| 1928 | 1,8 | 37,7 | | | |

*Các bước.*

1. Vẽ hai trục, thỏ nằm ngang từ 0 đến 140, linh miêu đi lên từ 0 đến 80.
2. Đánh các năm 1918 đến 1928 thành chấm và viết năm cạnh mỗi chấm. Dùng ngón tay đi từ năm này sang năm sau. Ngón tay quay theo chiều nào?
3. Làm như vậy với các năm 1881 đến 1889 trên một tờ giấy thứ hai.
4. Trong mỗi vòng, tìm năm đỉnh của thỏ và năm đỉnh của linh miêu.
5. Các đỉnh của thỏ trong toàn bộ số liệu là 1853, 1863, 1875, 1886, 1895, 1904, 1912, 1923 và 1933. Tính tám khoảng cách và trung bình của chúng.
6. Độ cao của chín đỉnh này là 88, 153, 101, 135, 86, 70, 76, 81 và 90. Chia số lớn nhất cho số nhỏ nhất.

*Phân tích.* Hãy lập một bảng có bốn dự đoán ở các hàng, và các cột "mô hình", "1918 đến 1928", "1881 đến 1889" và "toàn bộ số liệu". Viết "có", "không" hoặc "không biết được" vào mỗi ô.

*Cái gì có thể sai.* Một tấm da không phải là một con vật. Năm trong sổ có thể là năm bán. Các con số được đọc từ một đồ thị, nên chữ số cuối không có nghĩa gì. Và hai vòng do một tác giả chọn là một mẫu kém: vòng đầu được chọn vì nó đẹp.

*Tiếp theo.* Lấy một vòng khác từ bộ dữ liệu, một vòng mà bạn chọn trước khi nhìn thấy nó. Nó có làm bảng của bạn thay đổi không?
:::

## Các vòng nói gì

@fig:f5-09-fur-loops có câu trả lời cho bước 2 và 3. Vòng của thập niên 1920 có thể đứng trong sách giáo khoa, và nó đứng ở đó thật. Vòng của thập niên 1880 đi sai chiều, như thể linh miêu tăng trước và thỏ theo sau.

::: figure fig:f5-09-fur-loops {fig=f5-09-fur-loops width=1 alt="Số da thỏ theo chiều ngang và số da linh miêu theo chiều dọc, mỗi năm một chấm. Phần a: các năm 1918 đến 1928 đi sang phải dọc đáy đến 1923, đi lên, rồi trở về bên trái dọc phía trên, ngược chiều kim đồng hồ. Phần b: các năm 1881 đến 1889 đi lên góc trên bên phải năm 1886 rồi trở về thấp hơn một chút, một vòng mỏng theo chiều kim đồng hồ."}
Hai vòng của số liệu da thú, tính bằng nghìn tấm da. (a) Các năm 1918 đến 1928 quay như mô hình nói. (b) Các năm 1881 đến 1889 quay theo chiều kia. Dữ liệu từ [@maclulich1937].
:::

Năm 1973 Michael Gilpin xem các vòng từ 1875 đến 1904, tìm thấy những vòng như thế, và đặt cho bài báo cái tên "Do Hares Eat Lynx?", tức là "Thỏ có ăn linh miêu không?" [@gilpin1973].

Chúng không ăn. Vậy phải có điều gì khác tác động: một bệnh của thỏ, những người đặt bẫy chạy theo giá, hoặc các khoảng trống giữa những lần đếm. Một bản thảo công bố trước năm 2014 liệt kê những điều này và thêm rằng đếm quá thưa có thể làm một vòng đảo chiều [@cabella2014]. Không ai có thể quay lại để kiểm tra.

## Hàng rào trong rừng

Số liệu cũ không thể cho bạn biết chuyện gì sẽ xảy ra nếu không có linh miêu. Muốn biết thì phải có người thay đổi một thứ gì đó. Một nhóm ở Yukon đã làm vậy trên cả những mảnh rừng.

::: evidence ev:f5-09-fences (Kẻ săn mồi hay thức ăn làm thỏ giảm?)
*Câu hỏi.* Thỏ tuyết sụt giảm mạnh khoảng mười năm một lần. Đó là do kẻ săn mồi, do thức ăn mùa đông, hay cả hai?

*Phương pháp.* Charles Krebs và cộng sự đánh dấu những khu rừng rộng một kilômét vuông. Vài khu có hàng rào điện ngăn những kẻ săn mồi bốn chân. Vài khu được thêm thức ăn quanh năm, và một khu có cả hai. Họ đếm thỏ trong tám năm, qua một đỉnh và một lần giảm [@krebs1995].

*Đối chứng.* Những khu khác cùng cỡ không có hàng rào và không có thêm thức ăn. Nhưng hàng rào, và hàng rào kèm thức ăn, mỗi thứ chỉ có ở một khu [@krebs2001].

*Kết quả.* Ở đỉnh và trong lúc giảm, hàng rào làm số thỏ gấp đôi và thức ăn làm nó gấp ba. Cả hai cùng nhau cho nhiều gấp mười một lần, hơn tổng của hai tác dụng. Trong số những con thỏ mang máy phát sóng và đã chết, 95 phần trăm bị kẻ săn mồi giết và khoảng 3 phần trăm chết đói [@krebs2001].

*Loại trừ.* Một mô hình chỉ có thỏ và linh miêu. Thức ăn có vai trò, và sói đồng cỏ, ưng ngỗng và cú sừng lớn cũng vậy.

*Còn bỏ ngỏ.* Vì sao con số ở mức thấp từ hai đến bốn năm sau khi sụp xuống, và cái gì giữ những vùng rộng của Canada cùng nhịp [@krebs2001].
:::

Cú đánh rõ nhất đến từ một hòn đảo. Anticosti, ở cửa sông Saint Lawrence, không có linh miêu. Thỏ ở đó lên xuống như ở nơi khác, và những kẻ săn mồi khác giữ chỗ của linh miêu [@krebs2001]. Vậy chu kì không do cặp đôi trên đồ thị làm ra.

## Mô hình còn lại những gì?

| Điều mô hình đơn giản nhất nói | Điều đã tìm thấy |
| --- | --- |
| Kẻ săn và kẻ bị săn có thể dao động mà không cần cú đẩy nào từ bên ngoài | có thể, và các hàng rào ủng hộ một phần lớn của kẻ săn mồi |
| Kẻ săn mồi đạt đỉnh sau con mồi | trong phần lớn các vòng của số liệu, không phải trong mọi vòng |
| Mỗi điểm bắt đầu có vòng riêng mãi mãi | không: các đỉnh của thỏ chạy từ 70 đến 153 nghìn, vậy mà mười năm vẫn trở lại |
| Hai loài là đủ | không: những kẻ săn mồi khác và thức ăn mùa đông cũng thuộc về câu chuyện |

Dòng thứ ba đáng để suy nghĩ. Một chu trình trung tính không nhớ kích cỡ nào là đúng. Mỗi mùa đông khắc nghiệt sẽ dời thỏ sang một vòng khác vĩnh viễn, và sau một trăm mùa đông dao động có thể có bất kì cỡ nào. Thỏ thật không như vậy. Chúng trở lại một dao động khoảng mười năm, hết lần này đến lần khác. Điều đó đòi một mô hình kéo các lượt chạy về một vòng của riêng nó. Mục sau dựng một mô hình như thế.

Mô hình đúng ở một điều, và đó là một điều lớn. Sự chậm trễ nằm bên trong cặp đôi: kẻ săn mồi sinh ra muộn và chết đi muộn. Với loài thỏ, Krebs và cộng sự vẫn cho rằng Lotka và Volterra đúng một phần [@krebs2001]. Một bài tổng quan năm 2018 liệt kê năm câu hỏi còn để ngỏ [@krebs2018].

::: check chk:f5-09-what-a-pelt-counts
Giá da linh miêu tăng gấp đôi trong một năm, còn số linh miêu trong rừng giữ nguyên. Sổ sách của công ty cho thấy gì, và điều đó dời các chấm theo hướng nào trong mặt phẳng thỏ và linh miêu?
:::

::: check chk:f5-09-why-an-island
Vì sao một hòn đảo có thỏ mà không có linh miêu cho bạn biết về nguyên nhân của chu kì nhiều hơn một trăm năm số liệu da thú nữa?
:::
