---
title: Ánh sáng trở lại xanh lục hơn
source: content/F7-laboratory-methods/08-light-as-a-ruler/06-light-that-comes-back-greener.md
source_hash: "a76ad5f7"
translator: agent:f7-ch08
reviewed_by: ""
---

Hãy giơ một chai nước tonic trong nắng, trước một vật màu đen. Một ánh xanh lam nhạt nằm dọc phía mà nắng đi vào. Trong nước không có phẩm xanh. Nó chứa một ít quinine, và quinine nhận thứ ánh sáng bạn không thấy được rồi trả lại thứ ánh sáng bạn thấy được.

Năm 1852 George Gabriel Stokes nghiên cứu một dung dịch quinine như thế. Stokes trải ánh nắng ra bằng một lăng kính và đưa một cái ống đựng dung dịch đi qua các màu. Trong màu đỏ, vàng và lục, cái ống vẫn tối. Trong màu tím và ở phía ngoài màu tím, nơi mắt không thấy gì, cái ống sáng lên màu xanh lam [@stokes1852; @valeur2011]. Vậy ánh sáng đi ra không phải là ánh sáng đã đi vào. Stokes đặt tên cho hiện tượng này theo một khoáng vật cũng cho thấy nó, fluorspar.

::: definition def:f7-08-fluorescence (Huỳnh quang) {lean="none: the name of a physical process"}
**Huỳnh quang** là ánh sáng mà một phân tử phát ra trong vòng vài nanô giây sau khi hấp thụ một photon. Bước sóng của nó thường dài hơn bước sóng của ánh sáng đã bị hấp thụ.
:::

## Lên, lắng xuống, về lại

Vì sao dài hơn mà không ngắn hơn? Hãy nghĩ tới một quả bóng trong một ngôi nhà có cầu thang. Có người ném nó một phát lên tầng ba. Nó nảy xuống vài bậc tới chiếu nghỉ. Rồi nó rơi từ chiếu nghỉ xuống đất. Cú rơi ngắn hơn độ cao của cú ném.

Trong một phân tử, độ cao là năng lượng, như trong @fig:f7-08-up-and-down. Một electron không thể có năng lượng tuỳ ý: nó chỉ có một số mức nhất định, như cầu thang chỉ có một số bậc nhất định. Có một nhóm mức thấp và, cách xa phía trên, một nhóm mức cao. Bên trong một nhóm các bậc rất nhỏ, vì chúng thuộc về sự rung lắc của các nguyên tử.

::: mechanism mech:f7-08-up-and-down (Một vòng huỳnh quang)
1. **Lên.** Phân tử nhận một photon. Toàn bộ năng lượng của photon đi vào một electron, và electron ấy bây giờ ở một mức cao. Chỉ photon nào khớp với khoảng cách mới được nhận, và vì thế phân tử có màu.
2. **Lắng xuống.** Các nguyên tử rung lắc va vào hàng xóm, và electron đi xuống các bậc nhỏ tới mức thấp nhất trong các mức cao. Năng lượng mất đi trở thành nhiệt. Việc này mất ít hơn một nanô giây rất nhiều.
3. **Trả ánh sáng.** Sau vài nanô giây electron rơi xuống một trong các mức thấp. Năng lượng rời đi dưới dạng một photon mới. Nó nhỏ hơn photon đầu tiên đúng bằng các bậc nhỏ, nên ánh sáng đỏ hơn.
4. **Lại sẵn sàng.** Những bậc nhỏ cuối cùng cũng kết thúc thành nhiệt. Phân tử trở về như trước, và nó có thể nhận photon tiếp theo.

::: figure fig:f7-08-up-and-down {fig=f7-08-up-and-down width=1 alt="Bốn khung với cùng một cái thang: ba bậc sát nhau ở dưới thấp và bốn bậc sát nhau ở trên cao. Một mũi tên bên trái ghi năng lượng. Lên: một sóng xanh lam đi vào, và một chấm nhảy từ bậc thấp nhất lên trên cùng. Lắng xuống: chấm đi xuống bậc thấp nhất trong các bậc cao, với những nét lượn chỉ nhiệt. Trả ánh sáng: chấm rơi xuống một bậc thấp, và một sóng xanh lục dài hơn đi ra. Lại sẵn sàng: chấm ở bậc thấp nhất."}
:::
:::

Hình vẽ cho thấy năng lượng chứ không cho thấy vị trí: electron không trèo đi đâu cả. Đỏ hơn nghĩa là sóng dài hơn và photon nhỏ hơn. Năng lượng của một photon tỉ lệ nghịch với bước sóng của nó. Một protein màu lục nhận ánh sáng 488 nm và phát ra ánh sáng 507 nm mất $1 - 488/507 = 0.037$ năng lượng, chưa tới 4 phần trăm, dưới dạng nhiệt.

Không phải photon nào cũng trở lại. Trong một số vòng, electron xuống tới dưới mà chỉ cho ra nhiệt. Phần các vòng kết thúc bằng ánh sáng là **hiệu suất lượng tử**. Với EGFP, protein màu lục của nhiều phòng thí nghiệm, nó là 0,60 [@fpbase2019].

## Vì sao nó tìm được ít phân tử đến thế

Một ngọn đèn giữa cánh đồng nắng thì khó thấy, còn cũng ngọn đèn ấy trong đêm thì ở rất xa vẫn thấy. Đó là chỗ khác nhau giữa hai phương pháp. Độ hấp thụ hỏi ánh sáng đến nơi *ít hơn* bao nhiêu, và nó so hai con số lớn. Huỳnh quang hỏi về ánh sáng ở nơi trước đó không có ánh sáng.

Nó làm được vậy vì ánh sáng trở lại với một màu khác. Một kính lọc trước đầu dò chặn ánh sáng xanh lam của đèn và cho màu lục đi qua. Đầu dò còn đứng ở phía bên, nơi không có chùm sáng nào đi tới. Vì thế cái nền gần như tối.

::: estimate est:f7-08-one-bacterium (Một nghìn protein màu lục trong một vi khuẩn)
Một tế bào *Escherichia coli* có thể tích khoảng \qty{1}{\micro m^3}, tức $10^{-15}$ lít [@milo2015]. Giả sử nó chứa 1 000 phân tử EGFP. Độ hấp thụ có thấy được chúng không?

*Nồng độ.* Chia 1 000 phân tử cho hằng số Avogadro: chúng là $1.7 \times 10^{-21}$ mol. Trong $10^{-15}$ lít, chừng ấy cho $1.7 \times 10^{-6}$ mol trên lít.

*Độ hấp thụ.* Ở 488 nm hệ số của EGFP là 55 900 lít trên mol và xentimét [@fpbase2019]. Quãng đường qua tế bào khoảng $10^{-4}$ xentimét. Vậy độ hấp thụ là
$$ 55900 \times 1.7 \times 10^{-6} \times 10^{-4} = 9.5 \times 10^{-6}. $$

*Tính bằng photon.* Trong một triệu photon xanh lam đi qua tế bào, các protein lấy khoảng 22. Đầu dò sẽ phải phân biệt 1 000 000 với 999 978.

*Huỳnh quang.* Trong 22 photon ấy, phần 0,60 trở lại màu lục, khoảng 13 photon. Chúng đến từ một cái nền tối, và một đầu dò đếm từng photon thấy được chúng.
:::

Vì thế nhiều phương pháp ở các chương sau kết thúc bằng một thứ ánh sáng có màu. Trong kính hiển vi cũng thứ ánh sáng ấy cho thấy các phân tử nằm *ở đâu* [[fluorescence-microscopy>|(hiển vi huỳnh quang)]].

## Nó hỏng như thế nào

*Tế bào tự sáng.* Một số phân tử của sự sống phát huỳnh quang một chút, trong đó có vitamin và diệp lục. Đối chứng là một tế bào không mang nhãn nào, được xử lí theo cùng một cách.

*Nhiều quá thì tối quá.* Trong một dung dịch đặc, các lớp phía trước lấy hết ánh sáng xanh lam, và phía sau vẫn tối. Khi ấy tín hiệu tăng chậm hơn lượng chất, và cuối cùng nó hầu như không tăng. Đối chứng là đối chứng của Mục 3: pha loãng và đo lại.

*Ngọn đèn tắt.* Mỗi vòng mang một rủi ro nhỏ. Cứ nhiều nghìn vòng lại có một lần phân tử đang ở mức cao phản ứng, thường là với oxygen, và không bao giờ sáng nữa. Đó là sự **tẩy quang**. Ulrich Kubitscheck và các cộng sự theo dõi từng phân tử của một protein màu lục trong một dung dịch sánh. Không phân tử nào cho quá khoảng 400 000 photon trước khi tối đi [@kubitscheck2000].

Vậy một cuốn phim trong đó màu lục nhạt dần có hai cách giải thích. Protein có thể đã bị phân huỷ, hoặc ánh sáng đã tẩy nó. Một tế bào đối chứng chỉ được chiếu sáng lúc đầu và lúc cuối phân biệt hai khả năng này.

::: check chk:f7-08-shorter-wave
Một người bạn nói: "Tôi chiếu ánh sáng xanh lục 540 nm vào và thấy ánh sáng xanh lam 450 nm, vậy đó là huỳnh quang." Theo bốn bước trên, câu này sai ở đâu?
:::
