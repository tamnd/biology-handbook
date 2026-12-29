---
title: Một phần nhỏ với tác động lớn
source: content/L1-ecology/11-food-webs/04-a-small-part-with-a-large-effect.md
source_hash: "946e73de"
translator: agent:l1-ch11
reviewed_by: ""
---

Trong một cái vòm bằng đá, viên ở giữa, trên đỉnh, được đặt sau cùng. Nó không to hơn những viên bên cạnh. Lấy nó ra, và cái vòm đổ. Thợ xây gọi nó là đá khoá vòm, tiếng Anh là *keystone*.

Năm 1969 Paine dùng từ này cho con sao biển, và cái tên ở lại; tiếng Việt gọi loài như thế là loài chủ chốt. Chẳng bao lâu cái tên được dùng cho nhiều động vật và cây đến mức không nói gì hơn "quan trọng". Vì thế năm 1996 mười nhà sinh thái học, trong đó có Paine, đã viết ra nó nên có nghĩa là gì [@power1996].

## Hai câu hỏi, không phải một

Bước đầu tiên của họ là tách chữ "quan trọng" thành hai câu hỏi.

1. Nơi ấy mất gì khi loài đó ra đi?
2. Đã có bao nhiêu của loài đó?

Nếu bạn lấy đi phần lớn những gì sống trên một tảng đá, thì tảng đá trông khác đi là chuyện không có gì lạ. Lấy đi một phần năm mươi mà nó khác đi thì mới lạ.

Đây là một ví dụ với những con số bịa ra. Trên ba bờ biển, ta lấy đi một loài và đếm xem còn lại gì của những loài khác. Phần ở đây là phần trong khối lượng của mọi sinh vật.

| Loài bị lấy đi | Phần của nó trong khối lượng | Số loài trước | Số loài sau | Bị mất | Bị mất trên mỗi đơn vị phần của nó |
| --- | --- | --- | --- | --- | --- |
| A, một loài vẹm lớn | 0,5 | 20 | 10 | 0,5 | $0.5 / 0.5 = 1$ |
| B, một loài sao biển | 0,02 | 20 | 10 | 0,5 | $0.5 / 0.02 = 25$ |
| C, một loài ốc hiếm | 0,02 | 20 | 19,6 | 0,02 | $0.02 / 0.02 = 1$ |

A và B có cùng tác động. B và C có cùng khối lượng. Chỉ có B làm được nhiều với một phần nhỏ. Cột cuối cho thấy điều đó ngay.

## Tầm quan trọng của một loài

Bây giờ hãy viết cột cuối thành công thức. Gọi $t_N$ là giá trị của thứ bạn quan tâm khi có loài ấy, chẳng hạn số loài. Gọi $t_D$ là giá trị sau khi nó bị lấy đi. Gọi $p$ là phần của nó trong khối lượng của mọi sinh vật lúc trước. Tầm quan trọng trong quần xã là

$$I = \frac{t_N - t_D}{t_N} \cdot \frac{1}{p}.$$

Thừa số thứ nhất là phần bị mất, và thừa số thứ hai hỏi loài ấy ít đến đâu mà làm được thế. Mọi thành phần đều là số thường, nên $I$ không có đơn vị.

::: example ex:l1-11-importance-of-the-star (Một con số cho sao biển)
Trên dải bờ ở vịnh Mukkaw, 15 loài trở thành 8. Phần bị mất là $(15 - 8)/15 = 0.47$.

Bao nhiêu trong khối lượng trên đá là sao biển? Bài báo không nói. *Giả sử* là 0,02. Khi đó $I = 0.47 \times 1/0.02 = 23$.

Với phần là 0,1 thì được 4,7. Thừa số thứ nhất là đo được, thừa số thứ hai là ta đoán, nên đừng trích dẫn số 23.
:::

Hãy thử ba trường hợp giới hạn.

- Nếu loài ấy không làm gì, $t_D = t_N$ và $I = 0$.
- Nếu tác động của nó đúng bằng phần của nó, $I = 1$, như với A trong bảng.
- Nếu giá trị *tăng lên* khi loài ấy ra đi, $I$ âm. Một loài cỏ dại đẩy những cây khác ra có $I$ dưới không.

::: definition def:l1-11-keystone-species (Loài chủ chốt) {concept=keystone-species lean="none: 'large' has no fixed bound"}
**Loài chủ chốt** là loài có tác động lớn lên quần xã hay hệ sinh thái của nó, và tác động ấy cũng lớn hơn nhiều so với mức mà phần của nó trong khối lượng sống khiến ta nghĩ đến.
:::

Cả hai nửa đều tính, như @fig:l1-11-keystone-plot cho thấy. Một loài cây chiếm phần lớn khu rừng có tác động lớn, nhưng nó cũng là phần lớn những gì có ở đó. Các nhà sinh thái học gọi loài như thế là *loài ưu thế*. Một loài ốc hiếm mà mất đi không ai nhận ra thì không phải loại nào cả.

::: figure fig:l1-11-keystone-plot {fig=l1-11-keystone-plot width=1 alt="Một đồ thị với phần trong khối lượng sống ở phía dưới, từ 0,001 đến 1, mỗi nấc gấp mười, và tác động của việc lấy một loài đi ở trục đứng. Một đường cong đánh dấu chỗ hai thứ bằng nhau. Góc trên bên trái: chủ chốt. Góc trên bên phải: ưu thế. Các chấm: A ở 0,5 và 0,5 trên đường cong, B ở 0,02 và 0,5 cao hơn nhiều, C ở 0,02 và 0,02 trên đường cong, D ở 0,4 và 0,1 dưới đường cong."}
Một loài đứng ở đâu khi bạn hỏi cả hai câu. Trên đường cong, tác động bằng phần. Các chấm là những loài bịa ra trong bảng, cùng loài thứ tư, D, phổ biến và ít tác động. Theo một ý của Power và cộng sự [@power1996].
:::

## Không chỉ là kẻ săn mồi

Những loài chủ chốt đầu tiên là kẻ săn mồi: sao biển, và rái cá biển mà bạn sắp gặp. Từ đó còn lại ý nghĩ rằng loài chủ chốt phải là kẻ săn mồi ở trên đỉnh. Mười nhà sinh thái học không đồng ý. Họ kể đến hải li, loài đốn cây và biến một dòng suối thành cái ao. Họ kể đến cây sung ở một số khu rừng ấm, có quả nuôi nhiều chim và thú.

*Pisaster* là loài chủ chốt trên một tảng đá trong sóng dữ, và có thể không phải thế ở một vịnh lặng cách đó vài chục mét. Vậy "loài này có phải là loài chủ chốt không?" là nửa câu hỏi. Nửa kia là "ở đâu, và đối với cái gì?"

## Vì sao con số ấy hiếm đến thế

Ít loài có $I$ đo được. Một giá trị cần một lần lấy đi, một đối chứng, đủ thời gian và đủ số lần lặp lại. Với sao biển, việc này cần nhiều năm và một cái xà beng. Với voi thì không ai nên làm. Vì thế phần lớn loài chủ chốt được gọi tên nhờ so sánh các nơi. Bằng chứng ấy yếu hơn. Hãy coi cái tên như một khẳng định còn cần các con số.

Công thức cũng chỉ lấy một con số cho cả "quần xã". Đếm loài, và sao biển đứng cao. Đếm khối lượng của mọi sinh vật, và bờ biển không có nó có thể nặng hơn, vì một thảm vẹm dày thì nặng. Khi ấy cùng một con vật có hai giá trị của $I$, một trên không và một dưới không.

::: check chk:l1-11-work-out-i
Một loài chim chiếm 0,001 khối lượng sống trong một khu rừng. Ở một phần rào kín không có loài chim ấy, số loài cây giảm từ 40 xuống 34. Hãy tính $I$. Bạn còn cần gì nữa trước khi gọi loài chim là loài chủ chốt?
:::

::: check chk:l1-11-everything-is-key
Một tấm áp phích viết: "Hãy bảo vệ con ong, con ếch, cây sồi và con giun đất, tất cả đều là loài chủ chốt của công viên chúng ta." Với mỗi loài trong bốn loài, bạn sẽ hỏi người làm áp phích câu gì?
:::

Rong trên đá không bị sao biển ăn, mà nó biến mất cùng với sao biển. Những tác động như thế có một cái tên và một quy tắc cho dấu của chúng. Một cái ao có cá cho thấy cả hai.
