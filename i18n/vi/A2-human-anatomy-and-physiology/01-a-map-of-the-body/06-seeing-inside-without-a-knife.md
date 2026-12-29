---
title: Nhìn vào trong mà không cần dao
source: content/A2-human-anatomy-and-physiology/01-a-map-of-the-body/06-seeing-inside-without-a-knife.md
source_hash: "bc906100"
translator: agent:a2-ch01
reviewed_by: ""
---

Trong phòng tối, hãy áp một cái đèn pin vào lòng bàn tay. Ánh sáng đi qua các ngón tay thành màu đỏ, và bạn không thấy cái xương nào. Trong thịt, ánh sáng toả ra mọi hướng, và hình ảnh bị mất. Để nhìn vào trong một cơ thể, bạn cần một thứ đi vào, đi ra trở lại, và mang tin theo.

Người ta đã tìm ra vài thứ như thế. @fig:a2-01-four-methods cho thấy một lát cắt của bụng dưới con mắt của bốn thứ ấy. Hãy đi một vòng qua bốn hình và mỗi lần hỏi: cái gì đã được đo?

::: figure fig:a2-01-four-methods {fig=a2-01-four-methods width=1 alt="Cùng một lát cắt của bụng, bốn lần. X quang, bóng trên phim: các tia đi từ phía trước qua lát cắt, và một dải bên dưới cho thấy một hàng bóng, sáng dưới xương và tối dưới khí. CT, bóng của từng điểm: lát cắt với xương trắng, cơ quan xám, mỡ sẫm hơn và khí đen. MRI, tín hiệu của hydrogen: lát cắt với mỡ sáng, cơ quan xám và xương cứng tối. Siêu âm, tiếng vọng từ ranh giới: một hình quạt từ bên phải cơ thể cho thấy các ranh giới sáng, và nó tối ở sau khí và sau xương."}
Một lát cắt, bốn câu hỏi. Đây là những sơ đồ chúng tôi vẽ từ các đường viền của một người đàn ông, không phải hình ảnh từ một cỗ máy. Khí trong ruột được thêm bằng tay. Với dải X quang và CT, các sắc xám lấy từ bảng số cho từng loại chất.
:::

## Tia X: bao nhiêu đi qua được?

Cuối năm 1895, Wilhelm Röntgen tìm ra những tia đi xuyên qua giấy, gỗ và thịt. Ngày 22 tháng 12, bàn tay của Anna Bertha Röntgen đặt trên một tấm kính ảnh, và các xương cùng chiếc nhẫn hiện ra trên đó [@sen2021]. Röntgen không lấy bằng sáng chế.

Một tấm X quang là một cái bóng. Các tia bắt đầu từ một điểm, đi qua cơ thể và đến một tấm phim. Mỗi điểm của tấm phim cho biết còn lại bao nhiêu. Xương để lọt ít hơn cơ, vì calcium có nhiều electron trong mỗi nguyên tử hơn carbon và oxygen, và vì xương đặc hơn. Không khí để gần như tất cả đi qua.

::: example ex:a2-01-shadow-of-bone (Hai mươi xentimét nước)
Trong mỗi xentimét nước, một chùm tia mất cùng một phần. Với tia X có năng lượng 60 kiloelectronvolt, bảng số cho $\mu = \qty{0.206}{cm^{-1}}$ [@nistxray]. Sau $d = \qty{20}{cm}$ nước, khoảng bằng bề dày của một cái bụng, phần còn lại là:
$$ \mathrm{e}^{-\mu d} = \qty{0.0162}{}. $$
Vậy 98 trong 100 tia không đến nơi theo đường thẳng. Bây giờ hãy thay \qty{2}{cm} cơ bằng \qty{2}{cm} xương. Phần còn lại giảm xuống còn chưa đến một nửa. Bạn dễ dàng thấy điều đó. Thay chỗ cơ ấy bằng \qty{2}{cm} gan, và gần như không có gì đổi. Đó là lí do một tấm X quang thường cho thấy xương và phổi rất tốt, và nói được ít về các cơ quan mềm.
:::

Hình ảnh này còn một điểm yếu thứ hai. Tất cả những gì nằm trên một đường thẳng đều rơi vào một điểm. Một xương sườn ở trước và một xương sườn ở sau cho một cái bóng. Bạn thấy có bao nhiêu thứ cản đường, chứ không thấy chúng ở đâu.

## CT: nhiều cái bóng làm nên một lát cắt

Có thể lấy lại chữ *ở đâu* từ những cái bóng không? Có, nếu bạn lấy bóng từ nhiều phía. Nó giống một trò đố số. Đây là một lát cắt có bốn ô vuông. Bạn không được nhìn vào trong. Bạn chỉ biết tổng dọc theo các đường.

| | | tổng của hàng |
| --- | --- | --- |
| ? | ? | 5 |
| ? | ? | 9 |
| **tổng của cột:** 6 | 8 | |

Hãy thử. Bạn có thể tìm được vài đáp án: 3, 2 ở trên 3, 6 thì khớp, và 2, 3 ở trên 4, 5 cũng khớp. Hai hướng là chưa đủ. Bây giờ hướng thứ ba cho tổng của ô đầu và ô cuối: 9. Chỉ còn lại 3, 2, 3, 6. Mỗi hướng mới loại bớt những lát cắt sai. Một cỗ máy *chụp cắt lớp vi tính*, hay CT, làm việc này với hàng trăm nghìn ô vuông và khoảng một nghìn hướng.

@fig:a2-01-shadows cho thấy bốn bước.

::: mechanism mech:a2-01-slice-from-shadows (Một lát cắt từ những cái bóng)
1. *Một tia.* Một tia mảnh đi qua cơ thể trong mặt phẳng của lát cắt. Một đầu dò ở phía bên kia đo phần còn lại. Việc này cho một con số: có bao nhiêu thứ cản trên đường này.
2. *Một cái bóng.* Nhiều tia cạnh nhau cho một hàng số, là cái bóng của lát cắt nhìn từ hướng này. Dưới một phần đặc nó cao, và dưới khí nó thấp.
3. *Nhiều cái bóng.* Ống phát tia quay quanh người ấy, và ở mỗi hướng một cái bóng mới được ghi lại.
4. *Lát cắt.* Một máy tính tìm lát cắt duy nhất khớp với mọi cái bóng, và cho mỗi ô vuông nhỏ sắc xám của nó.

::: figure fig:a2-01-shadows {fig=a2-01-shadows width=1 alt="Bốn ô hình. Ô 1: một tia đi từ trên xuống qua một vật hình bầu dục có một vòng tròn đặc và một vòng tròn rỗng, đến một đầu dò. Ô 2: nhiều tia cạnh nhau cho một cái bóng, vẽ thành một đường cong bên dưới vật, cao dưới vòng tròn đặc và thấp dưới vòng tròn rỗng. Ô 3: ba cái bóng được lấy từ ba hướng quanh vật. Ô 4: một lưới ô vuông với các sắc xám cho thấy lát cắt mà máy tính tìm ra, với một mảng tối và một mảng trắng ở hai chỗ ấy."}
Từ một tia đến một lát cắt. Vật này là tưởng tượng. Ở ô 3 chỉ vẽ ba trong số nhiều hướng.
:::
:::

Godfrey Hounsfield mô tả cỗ máy đầu tiên loại này dành cho bệnh nhân vào năm 1973, và James Ambrose dùng nó cho thấy bên trong một cái đầu đang sống trông ra sao [@hounsfield1973; @ambrose1973]. Các sắc xám của CT mang tên người phát minh. Theo *đơn vị Hounsfield*, nước là 0 và không khí là âm 1 000. Từ các bảng số cho 60 kiloelectronvolt, bạn được khoảng âm 90 cho mỡ, cộng 44 cho cơ và cộng 1 900 cho xương cứng. Mỡ và cơ cách nhau đủ xa để thấy ranh giới. Một máy quét thật dùng hỗn hợp nhiều năng lượng, nên các giá trị của nó hơi khác.

Cái giá là bức xạ. Một tấm X quang cho từ 0,01 đến 10 milisievert, tuỳ phần cơ thể, và nhiều lần chụp CT cho 2 đến 20 [@mettler2008]. Bác sĩ cân điều này với điều họ cần biết. Đó là một câu hỏi dành cho bác sĩ chỉ định chụp, và là một câu hỏi chính đáng.

## MRI: hydrogen ở đâu, và nó trở về nghỉ thế nào?

*Chụp cộng hưởng từ*, hay MRI, không dùng tia X. Người ấy nằm trong một nam châm mạnh, thường là 1,5 tesla, tức khoảng 30 000 lần từ trường của Trái Đất. Hạt nhân của các nguyên tử hydrogen tự chúng cư xử như những nam châm tí hon. Một xung sóng vô tuyến làm chúng nghiêng đi. Chúng quay trở lại, và trong lúc ấy phát ra một tín hiệu vô tuyến yếu. Năm 1973 Paul Lauterbur cho thấy làm sao biết được tín hiệu đến từ đâu, nhờ một từ trường ở đầu này hơi mạnh hơn ở đầu kia [@lauterbur1973].

Tín hiệu đến từ hydrogen trong nước và trong mỡ. Một mô sáng đến đâu tuỳ vào việc có bao nhiêu hydrogen, và các hạt nhân của nó quay trở lại và lệch nhịp nhau nhanh đến đâu [@berger2002]. Các khoảng thời gian này khác nhau nhiều giữa những mô có lượng nước gần như bằng nhau. Vì thế MRI tách được mô mềm này với mô mềm kia, ở chỗ mà CT chỉ thấy một màu xám. Xương cứng và khí gần như không gửi gì và vẫn tối.

Có một lời cảnh báo cần nói ở đây. Nam châm luôn luôn hoạt động. Nó hút sắt, và có thể làm hại một người mang một số loại kẹp kim loại hoặc máy tạo nhịp tim [@berger2002]. Vì thế mọi người đều được hỏi về kim loại trước khi vào phòng.

## Siêu âm: tiếng vọng mất bao lâu?

Hãy vỗ tay trước một bức tường, và tiếng vọng cho bạn biết tường ở cách bao xa. Một đầu dò siêu âm vỗ tay vài nghìn lần mỗi giây, ở độ cao vượt xa những gì bạn nghe được. Nó lắng nghe tiếng vọng từ mỗi ranh giới giữa hai mô.

::: example ex:a2-01-echo (Ranh giới ở cách bao xa?)
Các máy lấy $v = \qty{1540}{m/s}$ làm tốc độ âm thanh trong mô mềm [@quarato2023]. Một tiếng vọng trở về sau $t = \qty{1.3e-4}{s}$. Âm đã đi vào rồi đi ra, nên ranh giới nằm ở độ sâu
$$ d = \frac{v\,t}{2} = \qty{0.1}{m}. $$
Đó là mười xentimét. Cả một đường của hình ảnh xong trong chưa đến một phần nghìn giây. Đó là lí do siêu âm có thể cho thấy một trái tim ngay khi nó đang đập.
:::

Một tiếng vọng mạnh đến đâu? Điều đó tuỳ vào việc hai bên khác nhau đến mức nào. Giữa mỡ và gan, khoảng 1 phần trăm âm quay lại, và 99 phần trăm đi tiếp đến những ranh giới sâu hơn. Giữa cơ và xương cứng, con số ấy có thể là 39 phần trăm. Giữa cơ và không khí, nó là 99,9 phần trăm [@quarato2023]. Vì vậy phía sau khí và phía sau xương, hình ảnh tối đen. Đó là lí do đầu dò nhìn tim qua khe giữa hai xương sườn, và lí do người ta bôi gel lên da: nó đẩy không khí đi.

## Bốn câu trả lời cạnh nhau

::: compare cmp:a2-01-four-methods (Mỗi phương pháp đo cái gì)
| | X quang | CT | MRI | Siêu âm |
| --- | --- | --- | --- | --- |
| cái được đo | tia đi qua được | tia đi qua được, từ nhiều phía | tín hiệu vô tuyến của hydrogen | thời gian và độ mạnh của tiếng vọng |
| cái bạn thấy | một cái bóng | một lát cắt | một lát cắt | một lát cắt |
| cho thấy tốt | xương, phổi | xương, khí, máu, vết thương mới | mô mềm, não, khớp | cơ quan chuyển động, dịch, thai nhi |
| yếu ở chỗ | cơ quan mềm | ranh giới giữa các mô giống nhau | xương cứng; cần thời gian và nằm yên | tất cả những gì nằm sau khí hoặc xương |
| tia X | có, ít | có, nhiều hơn | không | không |
:::

Không cột nào thắng. Một hình ảnh là câu trả lời cho một câu hỏi, được hỏi bằng một loại tia, từ trường hay âm thanh.

## Hình ảnh đúng đến đâu?

Bạn chỉ kiểm tra được điều này nếu sau đó có người mở cơ thể ra. Một nhóm ở Anh đã làm như vậy với những người đã mất mà cái chết được báo cho coroner, viên chức điều tra tử vong.

::: evidence ev:a2-01-scan-against-autopsy (Máy quét có thay được khám nghiệm tử thi không?)
*Câu hỏi.* Việc quét một người đã mất cho một nguyên nhân tử vong khác với cơ thể được mở ra thường đến đâu?

*Phương pháp.* Ian Roberts và các đồng nghiệp quét 182 người lớn ở Manchester và Oxford từ năm 2006 đến năm 2008, mỗi người bằng cả CT và MRI. Sau đó mỗi người được khám nghiệm tử thi đầy đủ [@roberts2012autopsy].

*Đối chứng.* Các bác sĩ đọc hình quét không biết kết quả khám nghiệm. Đó là làm mù (Tập F4, Chương 3). Hai người đọc CT và hai người khác đọc MRI.

*Kết quả.* Nguyên nhân tử vong theo CT sai ở mức nghiêm trọng trong 32 phần trăm số ca, và theo MRI trong 43 phần trăm. Khi các bác sĩ nói rằng họ chắc chắn về hình quét, tỉ lệ sai là 16 và 21 phần trăm.

*Loại trừ.* Ý cho rằng một trong hai cách quét có thể thay khám nghiệm tử thi trong những năm ấy. Nó cũng loại trừ ý cho rằng hình quét chẳng nói được gì nếu không có dao, vì phần lớn là đúng.

*Còn bỏ ngỏ.* Một cơ thể đã chết không có máu chuyển động, và từ đó đến nay các máy quét đã tốt hơn. Khám nghiệm tử thi cũng có thể sai, mà ở đây nó được coi là sự thật.
:::

Có hai điều ở lại với ta. Một hình ảnh có tỉ lệ sai, như mọi phép đo. Và các bác sĩ biết đôi điều về lỗi của chính mình: khi họ thấy chắc chắn, họ sai ít đi một nửa.

::: check chk:a2-01-which-method
Trong bốn phương pháp, bạn chọn cái nào để thấy (a) một van tim đang chuyển động, (b) một vết nứt ở xương bàn tay, (c) ranh giới giữa hai mô mềm trong não? Mỗi lần hãy nói cái gì được đo.
:::

::: check chk:a2-01-dark-behind-the-rib
Trong một hình siêu âm, một dải tối chạy ra xa đầu dò ở phía sau một xương sườn. Một sinh viên nói: "Ở đó không có gì." Bạn trả lời thế nào?
:::
