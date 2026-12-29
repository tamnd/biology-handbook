---
title: NAD đi vòng quanh
source: content/M1-proteins-and-enzymes/13-helpers/04-nad-goes-round.md
source_hash: "4a3335db"
translator: agent:m1-ch13
reviewed_by: ""
---

Hãy mở một chai bia. Alcohol trong đó được tạo ra ở bước cuối của một quãng đường dài, khi một tế bào nấm men đặt hai hydrogen lên một phân tử nhỏ tên là acetaldehyde.

$$\mathrm{CH_3CHO + NADH + H^+ \rightarrow CH_3CH_2OH + NAD^+}$$

Enzyme này là alcohol dehydrogenase. Hydrogen đi cùng hai electron đến từ NADH, dạng đầy của chất mang. Sau bước ấy chất mang đã rỗng, là $\mathrm{NAD^+}$, và nó trôi đi. Mục này đi theo nó.

## Một con thoi giữa hai enzyme

Nấm men chỉ có một kho chất mang nhỏ, và mỗi phân tử alcohol làm rỗng một chất mang. Nếu những chất mang rỗng cứ rỗng mãi, nấm men sẽ ngừng sau chừng một giây. Nó không ngừng, vì một enzyme khác lại làm đầy chúng. Ở đoạn trước trên đường từ đường tới alcohol, một enzyme lấy một hydride khỏi một mẩu của phân tử đường và đặt nó lên $\mathrm{NAD^+}$. Enzyme này làm đầy, enzyme kia làm rỗng (@fig:m1-13-nad-shuttle).

::: figure fig:m1-13-nad-shuttle {fig=m1-13-nad-shuttle width=1 alt="Hai enzyme màu mận, trái và phải, nối với nhau bằng một vòng gồm hai mũi tên. Trên enzyme bên trái, một mẩu đường cho đi một hydrogen với hai electron. Mũi tên trên chở NADH, chất mang đầy với một hydrogen màu đỏ, sang phải. Trên enzyme bên phải, acetaldehyde trở thành ethanol. Mũi tên dưới chở chất mang rỗng, NAD cộng, trở về bên trái."}
Một chất mang giữa hai enzyme. Bên trái, một enzyme lấy một hydride khỏi một mẩu đường và làm đầy $\mathrm{NAD^+}$. Bên phải, alcohol dehydrogenase dùng hydride ấy để tạo alcohol. Hydride là chấm đỏ. Chất mang đi vòng quanh, còn đường và alcohol thì đi qua. Không theo tỉ lệ.
:::

@fig:m1-13-nad-shuttle cho thấy vì sao một kẻ trợ giúp lỏng lại có ích. Nó buộc hai phản ứng vào nhau: phản ứng thứ nhất không chạy được nếu thiếu phản ứng thứ hai. Đó là lí do nấm men trong một cái chai kín tạo ra alcohol. Alcohol là thứ còn lại khi chất mang đã được làm rỗng.

Với enzyme, $\mathrm{NAD^+}$ là một vị khách như mọi cơ chất. Nó gắn vào, phản ứng rồi rời đi, và nó có tốc độ riêng và $K_\mathrm{M}$ riêng. Một số sách gọi một coenzyme như thế là đồng cơ chất.

## Một cái bóng ở 340 nanômét

Làm sao bạn nhìn được một phân tử cỡ này đang làm việc? Nhờ cái bóng của nó. NADH nuốt ánh sáng tử ngoại có bước sóng 340 nanômét. $\mathrm{NAD^+}$ thì không. Vậy ngay khi một hydride đậu lên vòng, dung dịch trở nên tối hơn với ánh sáng này, và khi hydride rời đi, nó trong trở lại.

Quy tắc là quy tắc trong phòng thí nghiệm [[spectroscopy|phổ học]] của F3: độ hấp thụ bằng nồng độ nhân với độ dài đường đi của ánh sáng, nhân với một hằng số của chất. Với NADH, hằng số ấy là 6 220 lít trên mol và xentimét. Bernard Horecker và Arthur Kornberg đo nó năm 1948 [@horecker1948], và người ta vẫn dùng nó hằng ngày.

::: example ex:m1-13-shadow (Từ một cái bóng tới một tốc độ)
Một ví dụ với các con số đặt ra. Bạn cho acetaldehyde, NADH và một giọt enzyme vào một hộp thuỷ tinh nhỏ rộng \qty{1}{cm}. Ở 340 nanômét, độ hấp thụ giảm từ 0,750 xuống 0,439 trong một phút.

*Lúc đầu có bao nhiêu NADH?* $0.750/6220 \approx 1.21 \times 10^{-4}$ mol mỗi lít, tức 121 micromol mỗi lít.

*Đã dùng bao nhiêu?* Mức giảm là $0.750 - 0.439 = 0.311$, và $0.311/6220 = 5.0 \times 10^{-5}$. Vậy 50 micromol mỗi lít đã mất trong một phút.

*Bao nhiêu alcohol được tạo ra?* Mỗi NADH cho một alcohol, vậy 50 micromol mỗi lít. Bạn chưa hề đo alcohol. Bạn đã đếm chất mang.
:::

## Hydrogen có đi thẳng sang không?

Hình vẽ cho thấy một hydrogen nhảy từ alcohol lên vòng. Nhưng nó cũng có thể đi vào nước, và vòng có thể lấy một hydrogen khác từ nước. Hai con đường cho cùng sản phẩm. Làm sao bạn phân biệt chúng? Bạn sơn hydrogen lên.

::: evidence ev:m1-13-deuterium (Hydrogen có đi qua nước không?)
*Câu hỏi.* Hydrogen có đi thẳng từ ethanol tới vòng của $\mathrm{NAD^+}$ không?

*Phương pháp.* Harvey Fisher, Eric Conn, Birgit Vennesland và Frank Westheimer làm ra ethanol có hai nguyên tử deuterium, tức hydrogen nặng, trên carbon tham gia phản ứng. Họ đưa nó cho alcohol dehydrogenase của nấm men cùng với $\mathrm{NAD^+}$ trong nước thường, rồi đếm deuterium trong coenzyme [@fisher1953].

*Đối chứng.* Cũng coenzyme ấy nhưng được làm đầy bằng một hoá chất thay cho enzyme. Một hoá chất không có túi gắn và đặt hydrogen lên cả hai phía của vòng phẳng.

*Kết quả.* Coenzyme do enzyme làm đầy có một nguyên tử deuterium trong mỗi phân tử. Nguyên tử kia ở lại trong acetaldehyde. Khi dùng coenzyme này để tạo alcohol từ acetaldehyde thường, toàn bộ deuterium của nó đi vào alcohol. Coenzyme do hoá chất làm đầy chỉ mất cho enzyme khoảng một nửa phần đánh dấu [@simoni2004].

*Loại trừ.* Một con đường đi qua nước. Ở đó các nguyên tử nặng sẽ lạc mất giữa vô số nguyên tử nhẹ. Nó cũng loại trừ việc enzyme lấy hydrogen từ cả hai phía của vòng.

*Còn bỏ ngỏ.* Thí nghiệm cho biết hydrogen từ đâu đến và đi về đâu. Nó không cho thấy các electron di chuyển cùng hydrogen trong một bước.
:::

Kết quả này có một điều bất ngờ. Hai hydrogen trên carbon của ethanol trông giống hệt nhau. Enzyme lại phân biệt được chúng. Nó lấy một và để lại một, lần nào cũng cùng một hydrogen. Trong túi gắn, phân tử chỉ nằm theo một cách, với một hydrogen hướng về phía vòng và hydrogen kia quay đi. Vòng phẳng cũng có hai mặt, và túi gắn chỉ cho alcohol thấy một mặt. Đó là lần đầu tiên có người thấy một enzyme làm điều này [@simoni2004].

## Mỗi vòng một giây

Chất mang bận rộn đến mức nào? Ta hãy tìm hiểu từ hai phép đo trên nấm men sống.

::: estimate est:m1-13-nad-round (Một vòng của NAD mất bao lâu?)
Một gam nấm men khô lớn lên nhờ đường chứa khoảng 5,8 micromol $\mathrm{NAD^+}$ và 1,2 micromol NADH [@agrimi2011]. Trong một phòng thí nghiệm khác, nấm men tương tự tạo 22 đến 23 milimol alcohol cho mỗi gam nấm men khô trong một giờ [@elbing2004].

*Kho.* $5.8 + 1.2 = 7.0$ micromol trong một gam.

*Mức dùng.* Mỗi phân tử alcohol làm rỗng một chất mang. 22 milimol trong một giờ là $22000/3600 \approx 6.1$ micromol trong một giây.

*Một vòng.* $7.0/6.1 \approx 1.1$ giây.

Hai con số đến từ hai chủng trong hai phòng thí nghiệm, vậy hãy tin độ lớn chứ đừng tin từng chữ số: khoảng một giây. Trong một phút, một tế bào dùng cả kho của nó năm mươi lần, và nó không làm ra chất mang mới nào.
:::

Vậy một tế bào cần nhiều đường và cần ít kẻ trợ giúp. Đường đi qua. Kẻ trợ giúp đi vòng quanh.

::: check chk:m1-13-air
Nấm men trong không khí có thể trao các electron của NADH cho oxygen. Nó có còn phải tạo alcohol để lấy lại $\mathrm{NAD^+}$ không?
:::

::: check chk:m1-13-curve-up
Bạn trộn ethanol, $\mathrm{NAD^+}$ và alcohol dehydrogenase. Độ hấp thụ ở 340 nanômét tăng hay giảm, và bạn thấy gì nếu quên enzyme?
:::
