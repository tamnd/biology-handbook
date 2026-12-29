---
title: Vì sao đun sôi chưa đủ
source: content/B1-microbiology/08-kill-stop-or-keep-out/02-why-boiling-is-not-enough.md
source_hash: "dbb7ddb4"
translator: agent:b1-ch08
reviewed_by: ""
---

Những tháng cuối năm 1876, John Tyndall ngâm cỏ khô cũ trong nước ấm ở một phòng thí nghiệm tại London. Ông gạn lấy nước ngâm, để cho trong, rồi đun sôi trong các bình thuỷ tinh. Nước thịt và nước củ cải vẫn trong sau năm phút đun sôi. Nước cỏ khô cũ thì không. Có mẫu vẩn đục sau một giờ đun sôi, có mẫu sau năm giờ, và một lần thậm chí sau tám giờ [@tyndall1881].

Chương 2, Vi sinh vật sinh ra từ vi sinh vật, kể trong cỏ khô có gì: những bào tử khô của *Bacillus*. Ở đây ta hỏi hai câu khác. Chúng có gì mà một tế bào đang sinh trưởng không có? Và rốt cuộc làm thế nào để diệt chúng?

## Bào tử làm gì với nhiệt

Nhiệt giết tế bào vì protein mất hình dạng. Một protein là một chuỗi gấp lại, và các nếp gấp được giữ bằng nhiều liên kết yếu, chẳng hạn liên kết hydrogen. Nước nóng lay chúng. Khi đủ nhiều liên kết buông ra cùng lúc, chuỗi mở ra và dính vào những chuỗi mở khác. Lòng trắng trứng trong chảo cho bạn thấy điều đó. Nước có phần trong việc này: nó thế chỗ những liên kết đã giữ nếp gấp.

Bây giờ hãy nhìn vào một [[endospore>|nội bào tử]]. Chương 3, Các phần của một vi khuẩn, đã vẽ một cái. Lõi của nó chứa ít nước. Ở một loại bào tử, nước chiếm khoảng một phần ba khối lượng, còn trong một tế bào đang sinh trưởng thì khoảng ba phần tư hoặc hơn [@coleman2007]. Trong một cái lõi khô và chật như thế, protein khó mà mở ra. Đây là lí do chính khiến bào tử chịu được nhiệt ẩm [@setlow2006]. DNA của nó được phủ bằng những protein nhỏ bảo vệ nó. Lớp áo bao quanh tất cả ngăn nhiều hoá chất ở bên ngoài.

Khi bào tử thức dậy, nó hút nước vào trong vài phút, và sự bảo vệ của nó mất đi. Hãy nhớ khoảnh khắc này, vì Tyndall đã dùng đến nó.

## Hai đường thẳng nói lên tất cả

Khác biệt lớn đến đâu? Người ta đã đo $D$ ở nhiều nhiệt độ cho *Escherichia coli* K-12 vô hại, và cho bào tử của *Geobacillus stearothermophilus*. Loài thứ hai là một vi khuẩn ưa nóng và không gây hại cho người. Bào tử của nó thuộc loại dai nhất từng biết, nên chúng được dùng làm phép thử cho nồi hấp. @fig:b1-08-heat-lines cho thấy cả hai.

::: figure fig:b1-08-heat-lines {fig=b1-08-heat-lines width=1 alt="Đồ thị thời gian để còn lại một phần mười, trên thang logarit từ một phần trăm phút đến một năm, theo nhiệt độ từ 50 đến 140 độ Celsius. Một đường dốc của tế bào sinh trưởng giảm từ vài giờ ở 50 độ xuống một phần trăm phút ở 68 độ. Một đường của bào tử nằm xa về bên phải và giảm ít dốc hơn. Các phần ngoài khoảng đã đo là đứt nét. Các đường chấm đánh dấu sữa ở 72, nước sôi ở 100 và nồi hấp ở 121 độ."}
Thời gian để còn lại một phần mười, với tế bào đang sinh trưởng và với bào tử. Nét liền: khoảng đã được đo. Nét đứt: vẫn đường ấy kéo dài thêm, tức là một phỏng đoán. Các đường lấy từ những phép khớp đã công bố cho *E. coli* K-12 trong nước canh [@garre2018] và cho bào tử *Geobacillus* trong thức ăn [@penalversoto2021].
:::

Thang đo lại đi theo phần mười, lần này là của *thời gian*. Với tế bào K-12, cứ thêm \qty{4.1}{°C} thì thời gian ngắn đi mười lần. Với bào tử thì cần \qty{8.7}{°C}.

Ở \qty{60}{°C}, tế bào K-12 có $D$ bằng 0,7 phút. Với bào tử, đường thẳng cho hơn 50 năm ở nhiệt độ ấy. Ở \qty{100}{°C} nó cho 692 phút, và ở \qty{121}{°C} khoảng 2,6 phút.

::: example ex:b1-08-boil-or-steam (Nước sôi và hơi nước nóng)
Một cái nồi chứa 1 000 bào tử *Geobacillus*. Bạn đun sôi nó một giờ. Còn lại bao nhiêu?

Ở \qty{100}{°C}, đường thẳng cho $D$ bằng \qty{692}{min}. Một giờ là $60/692 = 0.0867$ của một $D$. Tỉ lệ sống sót là $10^{-0.0867} = 0.819$. Vậy khoảng 820 trong số 1 000 bào tử vẫn còn đó.

Bây giờ cái nồi đứng trong hơi nước ở \qty{121}{°C} trong 15 phút, với $D$ bằng \qty{2.6}{min}. Đó là $15/2.6 = 5.77$ bước mười lần. Tỉ lệ là $10^{-5.77} = 1.7 \times 10^{-6}$. Từ 1 000 bào tử, số còn lại kì vọng là 0,0017: khoảng một nồi trong 600 nồi có một bào tử sống.

Hai mươi mốt độ làm được nhiều hơn tất cả những giờ bạn có thể đứng bên bếp.
:::

Những đường như thế đúng cho một chủng trong một chất lỏng. Trong nước mật chua ở @sec:killing-goes-by-tenths, một chủng *E. coli* khác có $D$ bằng nửa phút ở \qty{65}{°C}. Đường của K-12 trong nước canh sẽ cho vài giây. Còn *Geobacillus* là một nhà vô địch. Bào tử của phần lớn các loại khác chết trong nước sôi sau vài phút chứ không phải vài giờ.

## Hơi nước dưới nắp

Nước trong một cái nồi hở sôi ở khoảng \qty{100}{°C}. Lửa to hơn làm ra nhiều hơi hơn chứ không làm nhiệt độ tăng thêm. Muốn đi xa hơn, bạn phải đậy kín nồi. Khi đó hơi nước ép lên mặt nước, và nước chỉ sôi khi nó nóng hơn. Ở áp suất gấp đôi áp suất thường của không khí, điều này xảy ra ở khoảng \qty{121}{°C}.

Charles Chamberland, người làm việc với Louis Pasteur ở Paris, đã chế tạo một cái nồi như thế cho phòng thí nghiệm năm 1879 [@pasteurchamberland]. Nó được gọi là *nồi hấp tiệt trùng* (autoclave), và bệnh viện nào cũng có một cái. Nồi áp suất trong bếp làm việc theo cùng một cách.

Không phải áp suất diệt khuẩn. Áp suất ở đó để làm hơi nước nóng lên [@cdcsteam]. Còn hai điều nữa quan trọng. Hơi phải ẩm, vì chính nước mở các protein ra, và vì hơi khi đọng thành nước trên một dụng cụ nguội thì nhả ra nhiều nhiệt. Và không khí phải ra khỏi nồi trước, vì một túi không khí thì nguội hơn.

Bệnh viện làm sao biết rằng việc đã xong? Một dải giấy có bào tử *Geobacillus* được đưa vào nồi cùng với dụng cụ. Sau đó dải giấy được cho thức ăn và hơi ấm. Nếu không có gì mọc lên, hơi nước đã diệt được những bào tử dai nhất mà người ta tìm ra [@cdcsteam].

::: definition def:b1-08-sterilisation (Tiệt trùng) {lean="none: a term for a process and its aim"}
**Tiệt trùng** là một cách xử lí diệt hoặc lấy đi mọi vi sinh vật ở trên hay ở trong một vật, kể cả bào tử và các hạt virus. Vì việc diệt đi theo từng phần mười, không cách xử lí nào chắc chắn đạt tới "không còn gì". Vì thế với dụng cụ y tế, từ này có một con số: sau khi xử lí, xác suất để còn một vi sinh vật sống trên một chiếc phải nhiều nhất là một phần triệu.
:::

Các tiêu chuẩn cho nhà sản xuất hàng y tế viết quy tắc dưới dạng này [@lambert2021]. Đó lại là cái bình có ít hơn một tế bào.

## Mẹo của Tyndall

Tyndall không có nồi hấp. Tháng 1 năm 1877, sau hết lần thử hỏng này đến lần khác, một ý nghĩ đến với ông. Bào tử chịu được sôi, nhưng tế bào chui ra từ nó thì không. Không phải mọi bào tử thức dậy cùng lúc. Vậy không nên đun lâu hơn. Nên đun *lại*.

::: evidence ev:b1-08-hay (Mười phút một lần, hay mỗi lần một phút?)
*Câu hỏi.* Điều quyết định là thời gian đun sôi, hay cách chia thời gian ấy ra?

*Phương pháp.* Ngày 1 tháng 2 năm 1877, Tyndall rót nước cỏ khô vào 24 bình thuỷ tinh. Mỗi bình được đun đến sôi trong một phút vào buổi sáng và một phút vào buổi tối. Lần đun cuối là tối ngày 3 tháng 2. Giữa các lần, chúng đứng trong một phòng ấm [@tyndall1881].

*Dự đoán.* Nếu tổng thời gian sôi quyết định, vài phút lẻ phải kém hơn mười phút liền. Nếu bào tử chỉ chết sau khi đã thức dậy, các phút lẻ phải hơn.

*Đối chứng.* Các bình chứa cùng thứ nước ấy được đun sôi một lần trong mười phút. Còn nếu nước trong là do nhiệt đã làm nó hỏng đến mức không nuôi được gì nữa? Tyndall cho vi khuẩn sống hoặc cỏ khô vào những bình trong, và chúng sớm vẩn đục.

*Kết quả.* Trong 24 bình, 12 bình vẫn trong. Những bình đã sôi mười phút thì đục và phủ đầy váng sau hai ngày. Trong lần thử thứ hai với thứ cỏ khô khó trị nhất, chín trong mười bầu thuỷ tinh vẫn trong sau những lần đun ngắn gần như chưa tới sôi. Trong bốn bầu sôi mười phút, không bầu nào còn trong.

*Loại trừ.* Rằng tổng số phút quyết định. "Năm phút đun ngắt quãng," Tyndall viết, "có thể làm được nhiều hơn năm giờ đun liên tục."

*Còn bỏ ngỏ.* Một nửa số bình đầu tiên cũng vẩn đục. Một số bào tử đã không thức dậy trong ba ngày.
:::

@fig:b1-08-hay cho thấy điều gì xảy ra trong hai loại bình.

::: figure fig:b1-08-hay {fig=b1-08-hay width=1 alt="Tám bình tròn trong hai hàng, mỗi hàng bốn bình: lúc đầu, đã đun, vài giờ sau, cuối cùng. Cả hai hàng bắt đầu với các que và các hình bầu dục, chỉ còn hình bầu dục sau khi đun, và vài giờ sau lại có vài que. Hàng trên được đun sôi một lần mười phút, và bình cuối của nó tối màu và đầy que. Hàng dưới được đun nóng một phút lặp lại nhiều lần, và bình cuối của nó trong."}
Nước cỏ khô có tế bào đang sinh trưởng (que) và bào tử (hình bầu dục). Nhiệt giết các que và để lại các hình bầu dục. Ở hàng trên, những bào tử thức dậy sinh trưởng được, và nước vẩn đục. Ở hàng dưới, mỗi lần đun mới bắt được những bào tử đã thức dậy từ lần trước. Đây là hình vẽ, và các vi sinh vật được vẽ quá to.
:::

Đây là câu trả lời cho tiên đoán thứ hai của bạn. Bình có những phút lẻ có nhiều khả năng vẫn trong hơn, dù không phải bình nào cũng vậy.

Mẹo này có giới hạn. Nó cần những bào tử chịu thức dậy. Trong nước thường, không có gì để ăn, phần lớn chúng ngủ tiếp, và bao nhiêu lần đun ngắn cũng không chạm tới chúng.

## Đun sôi để làm gì

Vậy đun sôi có vô ích không? Ở nhiều nơi người ta phải đun sôi nước uống, và việc đó bảo vệ họ tốt. Những vi sinh vật làm người ta ốm vì nước bẩn hầu hết là tế bào đang sinh trưởng, virus hoặc [[protist>|nguyên sinh vật]], không có cái lõi khô như thế. Chúng chết khi nước sôi, hoặc trước đó. Vài bào tử *Bacillus* đang ngủ trong cốc không làm hại một người khoẻ mạnh uống nước ấy.

Vậy nước đun sôi *uống được an toàn* và nó *không vô trùng*. Nếu nó đứng một tuần trong căn bếp ấm, có thể có thứ gì đó mọc lên. Với phần lớn việc trong đời, điều thứ nhất là điều bạn cần. @sec:clean-sterile-or-safe trở lại với khác biệt này.

::: check chk:b1-08-air-pocket
Một nồi hấp được xếp chặt đến mức không khí còn kẹt giữa hai cái bát. Đồng hồ chỉ đúng áp suất. Vì sao hai cái bát có thể chưa vô trùng?
:::
